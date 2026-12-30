#!/usr/bin/env python3
"""Validate the 30 December 2026 release against the original MODS and issue table."""
import argparse
from collections import Counter
import csv
from datetime import date
from hashlib import sha256
from importlib.metadata import version
import json
from pathlib import Path
import re
import xml.etree.ElementTree as ET

from pymarc import MARCReader, parse_xml_to_array

MODS = "{http://www.loc.gov/mods/v3}"
XML = "{http://www.loc.gov/MARC21/slim}"


def require(test, what):
    if not test:
        raise ValueError("Validation failed for " + what)


def digest(data):
    return sha256(data).hexdigest()


def scan(raw):
    """Independently inspect record, directory and field boundaries in octets."""
    p = 0
    while p < len(raw):
        head = raw[p:p+24]
        require(re.fullmatch(rb"[0-9]{5}naa a22[0-9]{5}3  4500", head), "leader")
        size, base = int(head[:5]), int(head[12:17])
        chunk = raw[p:p+size]
        require(len(chunk) == size and chunk[-1:] == b"\x1d", "record length")
        require(25 < base < size and (base-25) % 12 == 0 and chunk[base-1] == 30, "directory")
        addr = base
        tags = []
        for cursor in range(24, base-1, 12):
            row = chunk[cursor:cursor+12]
            require(row.isdigit(), "directory coding")
            tag, length, start = row[:3], int(row[3:7]), int(row[7:])
            require(addr == base+start and length > 1, "field extent")
            field = chunk[addr:addr+length]
            require(len(field) == length and field[-1:] == b"\x1e", "field terminator")
            require(b"\x1e" not in field[:-1] and b"\x1d" not in field, "embedded delimiter")
            field.decode("utf-8", errors="strict")
            if int(tag) >= 10:
                require(re.fullmatch(rb"[0-9 ]{2}(?:\x1f[a-z0-9][^\x1f]+)+", field[:-1]), "subfield format")
            else:
                require(b"\x1f" not in field, "control field")
            tags.append(tag)
            addr += length
        require(addr == size-1 and tags == sorted(tags), "payload layout")
        yield chunk
        p += size


def verify(src, folder):
    modsfile = src / "journal-credits.mods.xml"
    versions = src / "issue-15A-versions.csv"
    xml = folder / "journal-credits.marcxml"
    binary = folder / "journal-credits.mrc"
    require(digest(modsfile.read_bytes()) == "6e77edaa698029f87ebd5c175b65292a4e04a1eda4f8b0df742dba6342b0dd86", "MODS snapshot")
    require(digest(versions.read_bytes()) == "b2c7a52de0dd4085d96e051d8e4e6c8c3ff6d9625826854cb74d9aa5a49c1561", "issue table")
    mods = ET.parse(modsfile).getroot()
    for elem in mods.iter():
        require(elem.tag.startswith(MODS), "MODS namespace")
        elem.tag = elem.tag[len(MODS):]
    with versions.open(encoding="utf-8-sig", newline="") as stream:
        table = {tuple(row) for row in list(csv.reader(stream))[1:]}
    data = binary.read_bytes()
    pieces = list(scan(data))
    records = list(MARCReader(data, to_unicode=True, utf8_handling="strict"))
    xmldoc = ET.parse(xml).getroot()
    require(xmldoc.tag == XML+"collection", "MARCXML collection")
    parsed = parse_xml_to_array(str(xml), strict=True)
    require(len(mods) == len(xmldoc) == len(records) == len(parsed) == len(pieces) == 832, "record count")
    ids, urls, pairs, dates = set(), set(), set(), []
    roles, links = Counter(), Counter()
    later = 0
    for source, element, rec, via_xml, block in zip(mods, xmldoc, records, parsed, pieces):
        require(rec is not None and block == rec.as_marc() == via_xml.as_marc(), "PyMARC round trip")
        require(element.tag == XML+"record" and element.get("type") == "Bibliographic", "XML record type")
        require(element.findtext(XML+"leader") == block[:24].decode("ascii"), "encoded leader")
        ident = source.findtext("recordInfo/recordIdentifier")
        ref = rec["001"].data
        require(ref == "ISP-JC-" + digest(ident.encode("utf-8"))[:24], "local identifier")
        ids.add(ref)
        urls.add(ident)
        title = source.findtext("titleInfo/title")
        dt = source.findtext("originInfo/dateIssued")
        dates.append(date.fromisoformat(dt))
        path_date = date.fromisoformat("/".join(ident.split("/")[3:6]).replace("/", "-"))
        later += path_date > dates[-1]
        tags = "001 007 008 040 245 264 300 336 337 338 500 588 700 773".split() + ["856"]*len(list(source.iter("url")))
        require([f.tag for f in rec.fields] == tags, "tag sequence")
        require(rec["007"].data == "cr " + "|"*11, "remote resource")
        require(rec["008"].data == "261230e" + dt.replace("-", "") + "bcc|||||o|||||||| ||||| d", "date and fixed fields")
        require(rec["040"]["a"] == rec["040"]["c"] == source.findtext("recordInfo/recordContentSource"), "source")
        require(rec["245"]["a"] == title and rec["264"]["c"] == dt, "title and publication date")
        skip = {"An": "3", "A": "2", "The": "4"}.get(title.split(" ")[0],"0")
        require(list(rec["245"].indicators) == ["0",skip], "title indicators")
        notice = source.findtext("note")
        require(notice == rec["500"]["a"], "partial responsibility")
        roles[notice.split("credited as ")[1].split(".")[0]] += 1
        person = rec["700"]
        require(person["a"] == "Jacobsen, Scott Douglas" and person["1"] == source.find("name").get("valueURI"), "person identifier")
        codes = [e.text for e in source.findall("name/role/roleTerm")]
        require(person.get_subfields("4") == codes, "relator codes")
        require(person.get_subfields("e") == [{"ivr": "interviewer", "aut": "author"}[r] for r in codes], "relator terms")
        require(rec["773"]["x"] == source.findtext("relatedItem/identifier") == "2369-6885", "host ISSN")
        require(rec["773"]["t"] == source.findtext("relatedItem/titleInfo/title"), "host title")
        actual = [(f["y"], f["u"]) for f in rec.get_fields("856")]
        want = [(u.get("displayLabel"), u.text) for u in source.findall("location/url")+source.findall("relatedItem/location/url")]
        require(actual == want and dict(actual)["Publisher archive"] == ident, "labelled URLs")
        links.update(k for k, v in actual)
        relation = ["".join(f.indicators) for f in rec.get_fields("856")]
        if len(actual) == 3:
            require(rec["773"]["g"] == "Issue 15.A" and relation == ["40", "41", "42"], "issue 15.A links")
            pairs.add((title, dt, actual[0][1], ident, actual[2][1]))
        else:
            require(not rec["773"].get_subfields("g") and relation == ["40"], "other links")
    require(len(ids) == len(urls) == 832, "unique IDs and archive URLs")
    require(pairs == table and len(pairs) == 16, "issue 15.A pairing")
    require(later == 113, "dates retained despite later URLs")
    require(roles == {"interviewer":523, "author":274, "author and interviewer":32, "co-author":2, "co-interviewer":1}, "role totals")
    return {
        "release_date": "2026-12-30", "result": "pass", "pymarc_version": version("pymarc"),
        "records_per_format": len(records), "unique_001": len(ids), "unique_archive_urls": len(urls),
        "date_range": [str(min(dates)), str(max(dates))], "archive_path_later_than_credited_date": later,
        "role_notes": dict(roles), "links_by_label": dict(links), "issue_15A_pairs_matched": len(pairs),
        "binary_octet_range_per_record": [min(map(len,pieces)), max(map(len,pieces))],
        "binary_directory_checks": len(pieces), "identical_binary_roundtrips_from_both_formats": len(records),
        "scope": "Local structural checks and field comparison to the source. No remote link checks, XSD certification or library acceptance implied.",
        "sha256": {p.name:digest(p.read_bytes()) for p in [modsfile, versions, binary, xml]}
    }


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("finding_aid", type=Path)
    ap.add_argument("--out", type=Path, default=Path(__file__).resolve().parent)
    args = ap.parse_args()
    print(json.dumps(verify(args.finding_aid, args.out), indent=2, sort_keys=True))
