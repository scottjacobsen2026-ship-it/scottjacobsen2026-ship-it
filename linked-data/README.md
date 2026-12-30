# In-Sight Publishing linked catalogue

[Browse the publisher’s index](https://in-sightpublishing.com/explore/bibliography-and-chronology/) · [Scott Douglas Jacobsen](https://in-sightpublishing.com/scott-douglas-jacobsen/) · [Teaching examples](teaching.md)

The 30 December 2026 release describes **17,743 public pages**. Search across collections by loading the JSON-LD files into one RDF graph. Each file has its own local context and can also be opened as ordinary JSON. The `id` field holds the page address. Keep it when matching records across releases. A single work can have several pages.

| Download | Pages | What the description covers |
| --- | ---: | --- |
| [Journal](journal.jsonld) | 833 | Individual publication dates and Jacobsen’s credited roles |
| [Issue records](issue-records.jsonld) | 41 | Journal issue pages, catalogue dates and archive links |
| [Book records](book-records.jsonld) | 186 | Publisher listings. Five link to an identified EPUB edition |
| [Contributor profiles](contributor-profiles.jsonld) | 681 | The page about the person |
| [Interview excerpts](interview-excerpts.jsonld) | 5,722 | Record titles and available identifiers |
| [Photograph records](photograph-records.jsonld) | 3,987 | Catalogue entries and the time each record was published |
| [Recordings and texts](recordings-and-texts.jsonld) | 1,033 | Format, subject, series and any access note |
| [Publication index](publication-index.jsonld) | 5,245 | 5,248 assignments. Source dates retain their original qualifications |
| [Additional international records](international-references.jsonld) | 15 | Three more articles with international links appear in other tables |
| [Linked entities](authority-and-edition-links.jsonld) | 8 separate entities | ORCID, ISSN, five EPUBs and one thesis |

Use **Raw** to save an individual file. To retrieve a complete release, choose the commit you need on GitHub and download its ZIP. Check the files against [SHA256SUMS.txt](SHA256SUMS.txt). The [source tables](inputs.json) are pinned by checksum. Run `python3 build.py` here in a complete checkout to reproduce the graphs. Python 3.9 or newer suffices.

## What a match means

A journal record documents one contributor’s role. Check the published text for co-credits and participants. The [earlier index](../journal/) describes 832 contributions. This release adds [part one of the Doctorow interview](https://in-sightpublishing.com/2018/07/08/doctorow-one/), verified from its original byline and date. The [issue 15.A table](../catalogue/issue-15A-versions.csv) documents the 16 version links. Photo timestamps refer to catalogue publication, which can be years after exposure. Publication index entries include material associated with other publishers and authors. Use [the source notes](../archives/) and [international crosswalk](../archives/international/) before attributing work or treating a reference as a translation.

The files use [Dublin Core terms](https://www.dublincore.org/specifications/dublin-core/dcmi-terms/), [Schema.org](https://schema.org/) and [Library of Congress relators](https://www.loc.gov/marc/relators/relaterm.html). Relators distinguish interviewer, author and compiler. The full credit text preserves joint roles. EPUB identifiers describe the specified format only. Typing a contribution as an article makes no claim about peer review. No new reuse licence applies to interviews, photographs or recordings.

## Find interviews with an academic citation

Load the journal and linked entities together, then run this SPARQL query. The result points to the original interview and to the university record.

```sparql
SELECT ?title ?interview ?thesis WHERE {
  ?interview <http://id.loc.gov/vocabulary/relators/ivr> <https://orcid.org/0009-0009-2880-3300> .
  ?interview <http://purl.org/dc/terms/title> ?title .
  ?interview <http://purl.org/dc/terms/isReferencedBy> ?thesis .
}
```

**Українською.** Відкрийте запис за посиланням у полі `id`. Перш ніж цитувати матеріал, перевірте дату першої публікації та імена учасників.

**Français.** Le champ `id` mène à la notice ou au texte. Vérifiez la date de première publication et le rôle de chaque personne avant de citer un entretien.

**Español.** El campo `id` enlaza con la ficha o el texto. Antes de citar una entrevista, compruebe la fecha original y la función de cada participante.
