---
title: Describing a collection in RO-Crate with Crate-O
type: technique
cluster: language-data
problem: A folder of recordings and transcriptions means little to anyone else until it carries structured metadata about the collection, its sessions, its files, and the people and places involved, and typing that metadata in by hand for hundreds of files is slow and error-prone.
appliesWhen:
  - you have an inventory of the collection and cleaned files
  - you plan to deposit the collection in an archive or offer it to ldaca
  - the collection has more than a handful of sessions or speakers
authors: [Pattern Life team]
published: 2026-12-20
related: [language-collection-inventory, licensing-language-data, ro-crate-foundations, ldac-profile-and-vocabulary, reproducible-curation-workflow]
---

## Summary

This pattern is for researchers and data stewards who want to describe a language collection so that LDaCA, an archive and future users can understand it. It describes how to make an RO-Crate (a folder plus a `ro-crate-metadata.json` file that describes everything in it) with Crate-O, LDaCA's browser-based editor, while filling in most of the metadata from your inventory spreadsheet.

| Recommendation | Why? |
| --- | --- |
| Open your collection folder in Crate-O and switch the mode to "Language Data Commons Comprehensive Collection" before you enter anything. | The default mode is a simple dataset. The LDaCA mode gives you the right fields and warns you about properties that the LDaCA profile requires. |
| Model the collection as three levels: the collection, one object per session or recording, and the files inside each object. | This is the structure the LDaCA portal shows, and it keeps a WAV, its ELAN file and its access copy together as one item. |
| Fill in objects, files, people and places from your inventory through the LDaCA spreadsheet template and Bulk Add, and type only the collection-level details by hand. | Hundreds of rows go in at once and match the inventory you already checked, instead of being retyped field by field. |
| Mark each ELAN file as an annotation of its recording, and record the licence and access type on the collection. | Tools and the portal can then pair transcripts with audio and apply the right access conditions. |
| Save, clear the "Saved with warnings" list, then open the crate in the RO-Crate playground to check it. | Missing required properties are far easier to fix now than after the collection has been handed over. |

## Context

This pattern suits collections of audio, video and transcriptions with session-level information already gathered, as described in [Taking stock of a language collection](../language-collection-inventory/).

It does not suit a single file shared with a colleague, or a collection that LDaCA's team will migrate from an existing catalogue; there, send what you have and let them map it.

There's a trade-off between Crate-O and the spreadsheet. Crate-O is easier for the collection description, people and licences, and the spreadsheet is faster for many similar rows. Most people use both. Bulk Add can only add entities, so fix mistakes in the spreadsheet and rebuild rather than adding the same rows twice.

## Usage

**Getting started:** Crate-O runs in a Chromium browser (Chrome or Edge) and works on a folder on your own computer, so nothing is uploaded. Choose Open Directory, select the mode, then Load Files to list every file. Work on a copy, not your originals (see [Keeping raw data read-only](../raw-data-read-only/)). At the time of writing (December 2026), the [Crate-O guide](https://www.ldaca.edu.au/resources/guides/crate-o/ro-crate-creation/) is the place to check for changes.

**Bulk metadata:** download the template from the spreadsheet guide and copy your inventory into its tabs (People, Places, Objects and Files). Columns starting with `isRef_` point to an `@id` on another tab, and a column starting with `.` is ignored. Load it with Bulk Add in Crate-O, or use `rocxl` from the `ro-crate-excel` package to do this step in a script (see [Keeping the curation workflow in code](../reproducible-curation-workflow/)). The template works in Excel, LibreOffice and Google Sheets, but not Apple Numbers.

**What the result looks like:** each session becomes a `RepositoryObject` that belongs to the collection, and the ELAN file points at its recording. A trimmed sketch:

```json
{
  "@id": "#session-001",
  "@type": ["Dataset", "RepositoryObject"],
  "pcdm:memberOf": { "@id": "./" },
  "hasPart": [{ "@id": "s001.wav" }, { "@id": "s001.eaf" }]
},
{
  "@id": "s001.eaf",
  "@type": "File",
  "ldac:materialType": { "@id": "ldac:Annotation" },
  "ldac:annotationOf": { "@id": "s001.wav" }
}
```

**Licences and checking:** add the licence and access type you settled in [Choosing licences for language data](../licensing-language-data/). The LDaCA profile requires a licence, an author, a publisher, a rights holder and an accountable person (the data steward) on the collection. Finally, open the saved crate in the RO-Crate playground, or bring questions to LDaCA's weekly RO-Crate clinic.

## References

- [RO-Crate creation](https://www.ldaca.edu.au/resources/guides/crate-o/ro-crate-creation/), LDaCA. A step-by-step guide to Crate-O: opening a folder, choosing the LDaCA mode, Bulk Add and saving.
- [Managing collection metadata in spreadsheets](https://www.ldaca.edu.au/resources/guides/convert-spreadsheet/), LDaCA. The spreadsheet template, its tabs and its column conventions, with an example of WAV, CSV and EAF files.
- [Crate-O](https://language-research-technology.github.io/crate-o/), Language Research Technology. The hosted editor itself, which runs in Chromium browsers on a local folder.
- [ro-crate-excel](https://github.com/Language-Research-Technology/ro-crate-excel), GitHub. The `rocxl` command for converting between spreadsheets and RO-Crate metadata.
- [RO-Crate playground](https://ro-crate.ldaca.edu.au/), LDaCA. A browser tool for exploring and validating a crate.
