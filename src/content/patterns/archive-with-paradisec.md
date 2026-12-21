---
title: Archiving with PARADISEC
type: process
cluster: language-data
problem: A cleaned corpus that lives only on your own drive can vanish with the next laptop or job change, and handing it to an archive without settling rights, access and file names first means delays, rework or the wrong people seeing sensitive texts.
appliesWhen:
  - you hold language material from the pacific or australia that should outlive your project
  - the originals and cleaned versions are ready and described
  - the community has agreed how the material may be accessed
authors: [Pattern Life team]
published: 2026-12-22
related: [describe-collection-in-ro-crate, choose-a-language-archive, consent-and-access-conditions, doi-for-language-collections, analysis-ready-text]
---

## Summary

This pattern is for linguists, language workers and RSEs who have finished cleaning a language corpus and want PARADISEC (the Pacific and Regional Archive for Digital Sources in Endangered Cultures) to keep it. It describes how a deposit works, from the first email to DOIs, and what is still your job afterwards.

| Recommendation | Why? |
| --- | --- |
| Sign up in the PARADISEC catalogue, then email admin@paradisec.org.au with a title, a description and the formats you plan to send, before you rename any files. | PARADISEC creates the collection and assigns its identifier, and that identifier becomes part of every file name. |
| Fill in the deposit form with the community's rights holders, their view on access, any special sensitivities, and Open or Closed Access, with a time period and an alternate contact for closed material. | The form is the agreement: by signing it you let PARADISEC decide on access in line with the community's interests, so it needs the community's wishes in writing. |
| Deposit the untouched originals alongside the cleaned and analysis-ready versions, the mapping tables and a short readme, as accepted formats such as .txt, .csv and .xml. | Future users can see exactly what was changed, and the archive takes plain open formats without conversion. |
| Name files `COLLECTION-ITEM-file.ext`, with uppercase identifiers, lowercase extensions and no hyphens or spaces inside a part. | PARADISEC's file names carry the collection and item identifiers and are case-sensitive, so names that follow its rules don't need renaming later. |
| Once the collection is in, check the catalogue entries and DOIs, then put the DOIs into your RO-Crate and your citations. | PARADISEC registers DataCite DOIs (prefix 10.26278) for collections, items and files, and they only help if people use them. |

## Context

This pattern suits language material from the Pacific and Australian region that someone will want in decades: inherited typescripts, wordlists, stories and their cleaned versions. It is the last step after [Describing a collection in RO-Crate with Crate-O](../describe-collection-in-ro-crate/), and it assumes you have chosen PARADISEC as described in [Choosing a language archive](../choose-a-language-archive/).

It does not suit material the community hasn't agreed to archive, or working files that still change weekly. Settle the first through [Settling consent and access conditions](../consent-and-access-conditions/) and keep the second in Git until a version is ready.

There's a trade-off in access. Open Access still requires a login and an agreement to PARADISEC's Conditions of Access, which limit use to non-profit research and education. Closed Access protects sensitive texts, but every request then goes through you or your nominated contact, possibly for years.

## Usage

**Inherited material:** if you collected, found or inherited a corpus, PARADISEC's deposit form treats you as the owner of the copy, so you can deposit it. That ownership doesn't extend to the community's cultural and intellectual property in the texts. Name the people and communities with rights in it, and if someone else's rights prevent a deposit, the form suggests either agreeing it with them or a limited period of closed access.

**Preparing files:** PARADISEC lists .txt, .xml, .html, .pdf and .rtf among its text formats, and asks you to convert .docx to .rtf or .pdf and .xlsx to .csv before sending anything. The layers from [Making analysis-ready versions of texts](../analysis-ready-text/) fit as they are: the original .txt files exactly as you received them, the cleaned and normalised .txt files, and a .csv of rows. Agree with PARADISEC what one item is, such as one text. Item identifiers can be at most 30 characters. A quick check:

```python
import re, pathlib
ok = re.compile(r"^[A-Z0-9]+-[A-Z0-9_]{1,30}-[a-z0-9_]+\.[a-z0-9]+$")
for f in sorted(pathlib.Path("deposit").iterdir()):
    if not ok.match(f.name):
        print("rename:", f.name)
```

**Metadata and delivery:** fill in PARADISEC's metadata spreadsheet, one row per item, from your inventory and RO-Crate, then refine the entries in the online catalogue (Nabu), where you get edit rights. You can't upload files yourself: PARADISEC's guide asks for a OneDrive, Dropbox or Google Drive link, and can set up a SharePoint folder or take a posted hard drive. It publishes no turnaround time, so ask in your first email. Its "Costing a deposit" page suggests budgeting for archiving in grant applications.

**After deposit:** the catalogue metadata is public even when the files are closed, so check that titles and descriptions say nothing sensitive. Keep your contact details current, answer access requests and tell PARADISEC when conditions change, such as closed texts opening after an agreed year. PARADISEC shares an RO-Crate-based API with LDaCA, and its catalogue viewer runs on Oni, the LDaCA portal's software. To have the collection in the LDaCA portal as well, ask LDaCA (see [Onboarding a collection to the LDaCA portal](../ldaca-portal-onboarding/)).

## References

- [Depositing material with PARADISEC](https://www.paradisec.org.au/deposit/), PARADISEC. The deposit steps, with links to the deposit form, the metadata spreadsheet and the Conditions of Access.
- [Getting started with PARADISEC](https://paradisec-archive.github.io/PARADISEC_workflows/02_getting-started.html), PARADISEC technical guides. The five deposit steps, Open and Closed Access, and how to send files by cloud link or hard drive.
- [Standard formats for data collection and archiving](https://paradisec-archive.github.io/PARADISEC_workflows/04_standard_formats.html), PARADISEC technical guides. The accepted text and annotation formats and the conversions to make before submission.
- [Catalog structure and file naming](https://www.paradisec.org.au/deposit/catalog-structure/), PARADISEC. Collections, items and files, and the rules for identifiers and file names.
- [PARADISEC](https://www.researchobject.org/ro-crate/paradisec), RO-Crate project. How PARADISEC is moving its metadata to RO-Crate and shares an API with LDaCA.
