# Matching 833 In-Sight journal contributions

30 December 2026 · In-Sight Publishing · ISSN 2369-6885

Use [identifiers.csv](identifiers.csv) to match a journal article across the publisher website, OAI-PMH and MARC 21. The table links 833 distinct URLs to 833 OAI identifiers and 833 MARC control numbers. Its final column distinguishes the 832 earlier entries from one addition. Use the publisher URL as a second check when a local catalogue assigns its own control numbers.

## Choose one import route

**New harvest.** Use the [journal service](https://in-sightpublishing.com/oai-journal/?verb=Identify) with base URL `https://in-sightpublishing.com/oai-journal/` and metadata prefix `oai_dc`. Begin with [ListRecords](https://in-sightpublishing.com/oai-journal/?verb=ListRecords&metadataPrefix=oai_dc). Continue with the same verb and the returned resumptionToken alone until it is empty. This dated collection describes Scott Douglas Jacobsen’s contributions. See the [publisher’s instructions](https://in-sightpublishing.com/explore/archival-standards/#oai-pmh-compatibility) for coverage and limitations.

**Library import.** For MARC or MODS, use the [original 832 records](../README.md#journal-credits-for-library-catalogues) and the matching one-record file below. If the original set is already loaded, only the supplement may be needed. Check the existing catalogue first. Each link describes the same addition.

| Format | Supplement |
| --- | --- |
| ISO 2709, UTF-8 | [MARC 21 binary](journal-7988.mrc) |
| MARC 21 XML | [MARCXML](journal-7988.marcxml) |
| Library of Congress MODS 3.7 | [MODS XML](journal-7988.mods.xml) |
| Original table columns | [CSV](journal-7988.csv) |

The [8 July 2018 interview with Cory Doctorow](https://in-sightpublishing.com/2018/07/08/doctorow-one/) has the local control number `ISP-JC-6d633972a22fc708cf183cf3` and [OAI identifier oai:in-sightpublishing.com:journal-7988](https://in-sightpublishing.com/oai-journal/?verb=GetRecord&identifier=oai%3Ain-sightpublishing.com%3Ajournal-7988&metadataPrefix=oai_dc). Jacobsen is the interviewer. [Issue 17.A](https://in-sightpublishing.com/issues/insight-issues/all-journal-issues/2018-issue-17-outliers-and-outsiders/) followed in September 2018. A [later copy](https://in-sightpublishing.com/2023/02/11/an-interview-with-cory-efram-doctorow-part-one/) is dated February 2023. Retain the relationship between versions when matching citations.

## What was checked

A Sickle 0.7.0 client retrieved all nine pages twice, once by GET and once by POST. The two results agreed with each other and with the [dated JSON-LD catalogue](../../linked-data/journal.jsonld). The records preserve original publication dates independently of the OAI metadata datestamp. Each listed credit concerns one contributor. Check the published text for the complete credits and reuse terms.

All 32 XML responses passed local schema validation, including the Dublin Core payloads. The MARCXML and binary supplement decoded to the same MARC record. All 832 earlier control numbers were retained. See the [check results](checks.json) and [SHA-256 manifest](SHA256SUMS.txt). These checks concern retrieval and record consistency. Each external service makes its own inclusion decision.
