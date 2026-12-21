---
title: Taking stock of a language collection
type: preparation
cluster: language-data
problem: Recordings and transcriptions pile up over years of fieldwork, and without a list of what exists you can't tell what belongs together, what's missing or what you're allowed to share.
appliesWhen:
  - you have folders or drives of recordings, transcriptions or texts from past fieldwork or projects
  - you plan to archive, share or describe the collection
  - more than one person recorded, transcribed or typed the material
authors: [Pattern Life team]
published: 2026-12-20
related: [raw-data-read-only, elan-file-hygiene, consent-and-access-conditions, describe-collection-in-ro-crate, data-provenance-notes]
---

## Summary

This pattern is for researchers who want to archive or share a collection of language recordings and transcriptions, or a corpus of texts. It describes how to list every file before you change anything, so that the rest of the work starts from a complete and trustworthy picture.

| Recommendation | Why? |
| --- | --- |
| Gather everything into one place and list it before you rename, convert or delete a single file. | The list is your baseline. It shows duplicates, gaps and odd files while you can still trace where they came from. |
| Keep one spreadsheet row per session (one recording event) or per text, with date, place, speakers or authors, languages, recorder or source, files and consent status. | Archives describe collections at this level (PARADISEC calls it an item, LDaCA an object), so the sheet becomes your metadata later. |
| Choose one naming scheme in which each `.eaf` shares its base name with the `.wav` it transcribes, and each text file has a stable, unique name. | Archives and online players pair transcriptions with media by file name, and a clean scheme makes the pairs obvious to people and scripts. |
| Make a checksum for every file at the start and keep the list with the collection. | A checksum is a file's fingerprint, so you can prove later that nothing was damaged or changed while copying. |
| Write "unknown" or a question in the sheet rather than guessing. | A guessed speaker name or date looks like a fact to everyone who reads the sheet after you. |

## Context

This pattern suits a fieldworker, a research team or a language centre with somewhere between a few dozen and a few thousand audio files, ELAN transcriptions, field notes and photos spread across laptops, drives and cloud folders.

It does not suit a collection that is already catalogued in an archive. Start from the archive's records instead, and only inventory the new material you are adding.

There's a trade-off between detail and getting it done. An inventory can easily grow into a full catalogue with summaries of every recording. Keep it to what you need to identify, pair and clear each session; the richer description comes later, when you [describe the collection in RO-Crate](../describe-collection-in-ro-crate/).

## Usage

**Gathering:** copy material from every laptop, phone, recorder card and old CD into one working folder, and treat that copy as untouchable from then on (see [Keeping raw data read-only](../raw-data-read-only/)). Note where each batch came from, because that is the start of its provenance (see [Recording data provenance](../data-provenance-notes/)).

**The spreadsheet:** use one tab for sessions, one for people and one for files. Give each speaker an identifier and use it in the sessions tab, so their full name appears only once. Add columns for consent status and any access restrictions you already know about, which you'll settle properly in [Settling consent and access conditions](../consent-and-access-conditions/). The LDaCA spreadsheet template already has People, Objects and Files tabs, so starting from it saves converting later. The sheet holds personal information, so keep it private.

**Naming:** PARADISEC's convention is a good default even if you deposit elsewhere: collection, item and file identifiers joined by hyphens, such as `EG1-FRED-20150108.wav` and `EG1-FRED-20150108.eaf`. Use only letters and digits inside each part, keep the parts short, and write extensions in lowercase. Rename copies with a script rather than by hand, and keep an "original name" column so you can always trace a file back. Then tidy the transcriptions themselves with [Tidying ELAN files](../elan-file-hygiene/).

**Checksums:** on Linux or macOS, `find raw -type f -exec sha256sum {} + > manifest-sha256.txt` writes one line per file, and `sha256sum -c manifest-sha256.txt` checks them again after every copy or transfer. MD5 is also fine for spotting accidental damage and is widely supported by archive tools.

## References

- [Catalog structure and file naming](https://www.paradisec.org.au/deposit/catalog-structure/), PARADISEC. How collections, items and files are identified, with the naming rules and the advice to remove duplicates before deposit.
- [Managing collection metadata in spreadsheets](https://www.ldaca.edu.au/resources/guides/convert-spreadsheet), LDaCA. The spreadsheet template with tabs for people, objects and files, which converts into an RO-Crate later.
- [Fixity and checksums](https://www.dpconline.org/handbook/technical-solutions-and-tools/fixity-and-checksums), Digital Preservation Coalition. What checksums are for, which algorithms to choose and how often to check them.
