#!/usr/bin/env python3
"""Convert the dated In-Sight MODS journal credit snapshot to two MARC formats."""
import argparse
from datetime import date
from hashlib import sha256
from pathlib import Path
import re
import xml.etree.ElementTree as ET

MODS = "{http://www.loc.gov/mods/v3}"
MARC = "http://www.loc.gov/MARC21/slim"
SOURCE_SHA256 = "6e77edaa698029f87ebd5c175b65292a4e04a1eda4f8b0df742dba6342b0dd86"
ROLES = {"aut": "author", "ivr": "interviewer"}
ENTRY_DATE = "261230"   # Creation of this local MARC release, YYMMDD.
FT, RT, SF = b"\x1e", b"\x1d", b"\x1f"


def check(condition, message):
    if not condition:
        raise ValueError(message)


def required(element, path):
    value = element.findtext(path)
    check(value and value.strip() == value, "Missing or ambiguous " + path)
    return value


def read_mods(source):
    raw = source.read_bytes()
    check(sha256(raw).hexdigest() == SOURCE_SHA256, "Review changed source and mapping before another release")
    root = ET.fromstring(raw)
    check(root.tag == MODS + "modsCollection" and len(root) == 832, "Unexpected MODS collection")
    for element in root.iter():
        check(element.tag.startswith(MODS), "Unexpected MODS namespace")
        element.tag = element.tag[len(MODS):]
    return root


def record_fields(item):
    """Return (tag, indicators, value) triples. Field order and URL labels are significant."""
    title = required(item, "titleInfo/title")
    identifier = required(item, "recordInfo/recordIdentifier")
    agency = required(item, "recordInfo/recordContentSource")
    published = required(item, "originInfo/dateIssued")
    name = item.find("name")
    personal = required(name, "namePart[@type='family']") + ", " + required(name, "namePart[@type='given']")
    orcid = name.attrib["valueURI"]
    roles = [el.text for el in name.findall("role/roleTerm[@authority='marcrelator']")]
    check(roles in [["aut"], ["ivr"], ["aut", "ivr"]], "Unrecognized credit")
    note = required(item, "note[@type='statement of responsibility']")
    host = item.find("relatedItem[@type='host']")
    serial = required(host, "titleInfo/title")
    issn = required(host, "identifier[@type='issn']")
    issue = host.findtext("part/detail[@type='issue']/number")
    links = [(u.attrib["displayLabel"], u.text) for u in item.findall("location/url")]
    check(links[-1] == ("Publisher archive", identifier), "Archive identifier mismatch")
    check(len(links) == (2 if issue else 1), "Unexpected resource count")
    check(date.fromisoformat(published).isoformat() == published, "Date must be YYYY-MM-DD")
    check(required(item, "typeOfResource") == "text", "Unexpected type")
    # The local number is based on the exact, unmodified archive URL, independent of order.
    control = "ISP-JC-" + sha256(identifier.encode("utf-8")).hexdigest()[:24]
    # 008 uses Books positions for textual monographic component parts (Leader/06-07 = aa).
    fixed = list("|" * 40)
    fixed[:18] = ENTRY_DATE + "e" + published.replace("-", "") + "bcc"
    fixed[23], fixed[32], fixed[38], fixed[39] = "o", " ", " ", "d"
    article = re.match(r"^(?:An|A|The) ", title)
    nonfiling = article.end() if article else 0
    yield "001", "", control
    yield "007", "", "cr " + "|" * 11
    yield "008", "", "".join(fixed)
    yield "040", "  ", [("a", agency), ("b", "eng"), ("c", agency)]
    yield "245", "0" + str(nonfiling), [("a", title)]
    yield "264", " 1", [("c", published)]
    yield "300", "  ", [("a", "1 online resource")]
    yield "336", "  ", [("a", "text"), ("b", "txt"), ("2", "rdacontent")]
    yield "337", "  ", [("a", "computer"), ("b", "c"), ("2", "rdamedia")]
    yield "338", "  ", [("a", "online resource"), ("b", "cr"), ("2", "rdacarrier")]
    yield "500", "  ", [("a", note)]
    yield "588", "0 ", [("a", "In-Sight Publishing, journal credits (MODS 3.7), 30 December 2026.")]
    # This is a contributor index. The source does not establish a complete main entry.
    personal_fields = [("a", personal)] + [("e", ROLES[r]) for r in roles]
    personal_fields += [("4", r) for r in roles] + [("1", orcid)]
    yield "700", "1 ", personal_fields
    parts = [("t", serial), ("x", issn)]
    if issue:
        parts.append(("g", "Issue " + issue))
    yield "773", "0 ", parts
    # Only issue 15.A carries both an original and a later version in this source.
    for label, url in links:
        relationship = "41" if issue and label == "Publisher archive" else "40"
        yield "856", relationship, [("u", url), ("y", label)]
    for url in host.findall("location/url"):
        yield "856", "42", [("u", url.text), ("y", url.attrib["displayLabel"])]


def serialize(fields, record):
    """Write the XML record and return the corresponding UTF-8 ISO 2709 record."""
    directory, payload = bytearray(), bytearray()
    leader = ET.SubElement(record, "leader")
    for tag, indicators, content in fields:
        if indicators:
            node = ET.SubElement(record, "datafield", tag=tag, ind1=indicators[0], ind2=indicators[1])
            field = indicators.encode("ascii")
            for code, value in content:
                ET.SubElement(node, "subfield", code=code).text = value
                field += SF + code.encode("ascii") + value.encode("utf-8")
        else:
            ET.SubElement(record, "controlfield", tag=tag).text = content
            field = content.encode("ascii")
        field += FT
        check(len(field) <= 9999, "Field length overflow")
        directory.extend(f"{tag}{len(field):04d}{len(payload):05d}".encode("ascii"))
        payload.extend(field)
    base = 24 + len(directory) + 1
    size = base + len(payload) + 1
    check(size <= 99999, "Record length overflow")
    leader.text = f"{size:05d}naa a22{base:05d}3  4500"
    check(len(leader.text) == 24, "Leader width")
    return leader.text.encode("ascii") + directory + FT + payload + RT


def convert(source, dest):
    mods = read_mods(source)
    root = ET.Element("collection", xmlns=MARC)
    data = bytearray()
    ids = set()
    for item in mods:
        fields = list(record_fields(item))
        key = fields[0][2]
        check(key not in ids, "Duplicate local identifier " + key)
        ids.add(key)
        data.extend(serialize(fields, ET.SubElement(root, "record", type="Bibliographic")))
    ET.indent(root, "  ")
    doc = ET.tostring(root, encoding="UTF-8", xml_declaration=True) + b"\n"
    dest.mkdir(parents=True, exist_ok=True)
    (dest / "journal-credits.marcxml").write_bytes(doc)
    (dest / "journal-credits.mrc").write_bytes(data)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path, help="journal-credits.mods.xml")
    parser.add_argument("--out", type=Path, default=Path(__file__).resolve().parent)
    args = parser.parse_args()
    convert(args.source, args.out)
