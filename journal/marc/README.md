# In-Sight journal credits in MARC

30 December 2026 • In-Sight Publishing • Fort Langley, British Columbia, Canada

Choose **one** import file. Both contain the same 832 abbreviated descriptions of items in *In-sight (Langley)*, ISSN 2369-6885. The records cover Scott Douglas Jacobsen’s contributions from 1 January 2015 through 22 March 2026. Consult the linked publications for complete credits.

- [MARC 21 binary](journal-credits.mrc) uses ISO 2709 and UTF-8.
- [MARCXML](journal-credits.marcxml) uses the Library of Congress MARC21 slim namespace.

Test in a staging catalogue. Match against existing records by the exact publisher archive URL in 856, then check title, date and host. Both formats and the source MODS describe the same records. The local identifier in 001 is `ISP-JC-` followed by the first 24 lowercase hexadecimal characters of SHA-256 over the exact MODS record identifier in UTF-8. Reordering the entries leaves these identifiers unchanged. No registered organization code or library holdings are asserted.

## Field choices

| Fields | Meaning |
| --- | --- |
| Leader, 007, 008 | Textual monographic component, abbreviated level, online access. The fixed fields use British Columbia from the finding aid. Language of the item remains uncoded. |
| 040, 245, 264 | Publisher metadata in English, source title and exact credited publication date. In 113 cases the URL path carries a later date. |
| 500, 588, 700 | The original credit note distinguishes two co-author credits and one co-interviewer credit from individual credits. The personal name entry carries the ORCID and all supplied relator codes. No principal creator is inferred. |
| 773, 856 | The serial title and ISSN identify the host. All 832 records link to the publisher archive. The 16 issue 15.A records also link to their 2017 originals and the issue. Each is one record with three links. |

## Reproduce the checks

Use Python 3.10 or later and the dated finding aid containing `journal-credits.mods.xml` and `issue-15A-versions.csv`. The converter uses the standard library. The validator requires PyMARC. In this directory, replace `../../catalogue` with the source folder if needed.

```sh
python3 -m pip install pymarc==5.4.1
python3 convert.py ../../catalogue/journal-credits.mods.xml
python3 validate.py ../../catalogue
```

The scripts check the source hashes before processing. A new snapshot requires a review of the mapping and expected totals. [Validation results](validation.json) cover the byte boundaries, equivalence after PyMARC import, credit text, links, roles, dates and 16 matched pairs. Live availability and individual library import policies require separate checks.

Consult the Library of Congress [record structure](https://www.loc.gov/marc/specifications/specrecstruc), [leader](https://www.loc.gov/marc/bibliographic/concise/bdleader.html), [dates](https://www.loc.gov/marc/bibliographic/concise/bd008a.html), [personal names](https://www.loc.gov/marc/bibliographic/bd700.html), [host items](https://www.loc.gov/marc/bibliographic/bd773.html), [electronic links](https://www.loc.gov/marc/bibliographic/bd856.html) and [MARCXML reference](https://www.loc.gov/standards/marcxml/xml/spy/spy.html).
