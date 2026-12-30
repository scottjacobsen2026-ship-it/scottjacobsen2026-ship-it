# In-Sight Publishing | Library finding aid

Fort Langley, British Columbia, Canada · 30 December 2026

[Scott Douglas Jacobsen](https://in-sightpublishing.com/scott-douglas-jacobsen/) · [ORCID](https://orcid.org/0009-0009-2880-3300) · [Publisher catalogue](https://in-sightpublishing.com/books/all-books/) · [Citation exports](https://in-sightpublishing.com/explore/cite-and-share/bibliographic-exports/)

## Locate an edition or issue

| File | Entries | How to use it |
| --- | ---: | --- |
| [Books and editions](book-preservation.csv) | 186 | Match the title to the publisher record. Find 48 Wayback capture links. Four recent captures await replay verification. |
| [Book citations in RIS](books.ris) | 135 | Import reviewed editions into a reference manager. |
| [Book PDF checksums](book-pdf-checks.csv) | 129 | Check the file behind a reviewed citation by page count and SHA-256. |
| [Journal issues](issue-preservation.csv) | 41 | Compare the publisher's issue page with a dated Internet Archive copy. |
| [EPUB editions](epub-editions.csv) | 5 | Compare the ISBN, edition, contributor role and catalogue link. |
| [MODS XML](epub-editions.mods.xml) | 5 | The same five EPUBs with machine-readable names, roles, identifiers and source links. |
| [MARCXML](epub-editions.marcxml) or [MARC 21](epub-editions.mrc) | 5 | Choose one format to import the five EPUB descriptions. |
| [Journal credits in MODS XML](journal-credits.mods.xml) | 832 | Look up an interview or article by title, publication date or Jacobsen’s role. |
| [Issue 15.A versions](issue-15A-versions.csv) | 16 | Match the articles published in 2017 with their later archive copies. |
| [Issue 15.A capture records](issue-15A-captures.csv) | 38 | Trace 16 articles through 30 Common Crawl captures, six catalogue listings and two archived errors. |
| [Historical book listings](historical-book-listings.csv) | 18 | Check the publisher’s historical Kindle identifiers against the 2015, 2016 and 2020 lists. |

The tables use UTF-8. Each publisher URL identifies one catalogue entry. Different editions can share a title. A blank field means that this table supplies no value. A catalogue year is retained only where the current review found no explicit year conflict. Confirm the edition against the publication before citing it.

The five EPUBs are a subset of the book table. Each ISBN refers to an EPUB only. Scott Douglas Jacobsen compiled the Noesis collection and is credited as author on the other four. The MODS 3.7 file uses MARC relator codes for those roles. Date precision follows the publisher's records.

## Using the records

The book citation file covers 135 of the 186 catalogue pages. The other 51 entries need further checks on editions, attribution or availability. Each ISBN in the RIS file is explicitly qualified in a note. The file checksums cover 129 reviewed editions with identified PDF files. A different checksum calls for a version check. It does not establish that an edition has changed.

The two MARC files describe the same five EPUBs. Field 001 contains a local publisher identifier. Field 020 qualifies the ISBN by format. Field 856 points to the catalogue page. Compare ISBNs and existing holdings before importing. The records use UTF-8 and omit unverified language codes. No library holdings are asserted.

The journal metadata describes one contributor’s role, including 523 interviewer credits, 274 author credits, 32 with both roles, two co-author credits and one co-interviewer credit. Each record links to its source for full credits. The date is the credited publication date. The host uses the registered serial title. The archive URL can carry a later date.

For [issue 15.A](https://in-sightpublishing.com/issues/insight-issues/all-journal-issues/2018-issue-15-outliers-and-outsiders/), the publisher’s annual list dates the issue January 2018. Some article headings differ. The version table pairs individual pages on the basis of the title, original date and text. The 16 pairs describe 16 interviews or instalments. The cover and [EBSCO accession 129178118](https://openurl.ebsco.com/contentitem/asn:129178118/) use Winter 2017. The complete 243-page PDF is still missing.

## Checking the sources

The capture table identifies individual WARC records. Its download addresses point to large compressed Common Crawl files. Use only the stated HTTP byte range, then decompress that record and compare the SHA-256 of the decompressed WARC. The two archived error responses document the failure of the original PDF links. Each timestamp identifies a web capture. The individual publication dates appear in the version table. No article pagination has been inferred.

The book table separates Kindle identifiers from ISBNs. A historical listing can identify the advertised edition even when the storefront has changed. Verify the specific copy before assigning contributor roles or citing pagination.

## Follow the serial

Use [ISSN 2369-6885](https://portal.issn.org/resource/ISSN/2369-6885) or [Sudoc 189596325](https://www.sudoc.fr/189596325) to identify the serial. Search under *In-Sight: Independent Interview-Based Journal* as well as *In-Sight: Interviews*. The journal uses editorial review. Cite the title printed on the individual publication.

The journal table gives the archive chronology. Combined issues count once. Some pages bring together separate articles and some issue numbers remain provisional. The preservation tables link to HTML captures. The PDF table also links directly to the archived 47-page [Casual edition of An Introduction to Informational Cosmology](https://web.archive.org/web/20150824112009id_/https://insightjournalonline.files.wordpress.com/2015/05/an-introduction-to-informational-cosmology-casual.pdf). Follow the publisher record to check availability of an underlying file. Access and reuse depend on the terms for each work.

[Journal article credits](../journal/) · [Public archive indexes](../archives/) · [Institutional references](https://in-sightpublishing.com/explore/digital-archive/institutional-record-and-correction-register/)
