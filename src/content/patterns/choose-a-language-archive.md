---
title: Choosing a language archive
type: preparation
cluster: language-data
problem: Recordings kept on a laptop, a project drive or a portal with no long-term commitment can disappear when a project, a grant or a person moves on, and the communities and researchers who need them lose access for good.
appliesWhen:
  - you hold recordings or transcriptions that should outlive your project
  - the material involves endangered languages or community sensitivities
  - a funder, ethics approval or community agreement expects long-term archiving
authors: [Pattern Life team]
published: 2026-12-20
related: [consent-and-access-conditions, doi-for-language-collections, ldaca-portal-onboarding, archival-audio-files, archive-on-zenodo]
---

## Summary

This pattern is for researchers who need a long-term home for a language collection. It describes how to choose between specialist language archives, your institution's repository and general repositories, and how that choice relates to the LDaCA portal.

| Recommendation | Why? |
| --- | --- |
| Shortlist archives whose mission matches your material: PARADISEC for Pacific and Australian endangered languages, ELAR for endangered-language documentation worldwide, The Language Archive (which takes some external deposits), AIATSIS for Aboriginal and Torres Strait Islander materials, and your institution's repository or Zenodo for corpora and derived data. | A specialist archive knows field recordings, archival formats and community protocols, and keeps the collection alongside related material. |
| Compare the shortlist on preservation commitment, access control, persistent identifiers and cost, and ask each one directly. | An archive that can't restrict sensitive items, or that doesn't issue identifiers, may force compromises you only discover after depositing. |
| Choose the archive before you finalise formats and metadata, and follow its deposit rules. | Each archive accepts particular formats, file names and metadata, so preparing for the right one avoids redoing the work. |
| Treat the LDaCA portal as a place to make the collection discoverable and accessible, alongside an archive, not instead of one. | LDaCA expects your collection to have a persistent identifier and a data steward already, and it doesn't issue identifiers itself. |
| Name a literary executor in your will for your field recordings. | PARADISEC recommends it, so that someone has the legal duty and the instructions to deposit recordings you still hold. |

## Context

This pattern suits field recordings, elicitation sessions, oral histories and corpora that someone will want in twenty years' time, especially material recorded with or for a community.

It does not suit working files that change every day. Those belong in your project storage and in Git (see [Keeping the curation workflow in code](../reproducible-curation-workflow/)) until a version is ready to deposit.

There's a trade-off between a specialist archive and a general repository. Specialist archives offer depositor-set access conditions and long-term custody, but they have deposit processes, formats and queues of their own. Zenodo and institutional repositories are quicker and issue DOIs straight away, but they offer cruder access options (Zenodo has open, closed, restricted and embargoed records) and less help with audio or cultural protocols.

## Usage

**Asking the right questions:** for each candidate, find out whether it is certified as trustworthy (CoreTrustSeal is the common certification), how it handles restricted or culturally sensitive items, which identifiers it issues and at what level, what it charges, and who decides on access requests. Read its deposit page before you email, and ask the community which archive they already know and trust.

**Knowing the main options:** PARADISEC, at the time of writing (December 2026), asks you to sign up in its catalogue, return a signed deposit form, fill in its metadata spreadsheet and then arrange delivery of the files. It mints DataCite DOIs, down to individual files, and keeps a 24-bit/96 kHz WAV as the archival master (see [Keeping archival audio masters](../archival-audio-files/)). The Language Archive in Nijmegen has a web deposit system for external depositors who have been given permission, and uses CMDI metadata. ELAR is now hosted by the Berlin-Brandenburg Academy of Sciences and Humanities, so check its deposit conditions with them directly. AIATSIS takes offers of collection material through an online form.

**Linking the archive and LDaCA:** once the collection is archived with an identifier (see [Getting a DOI for a language collection](../doi-for-language-collections/)), the LDaCA portal can offer it for search and analysis with the access conditions you set (see [Onboarding a collection to the LDaCA portal](../ldaca-portal-onboarding/)). PARADISEC's own catalogue viewer is now built on the same Oni software as the LDaCA portal.

## References

- [Depositing material with PARADISEC](https://www.paradisec.org.au/deposit/), PARADISEC. The deposit steps, access conditions, archival WAV standard and the advice on making a will.
- [Deposit Manual TLA](https://archive.mpi.nl/tla/deposit-manual-tla), The Language Archive. How external depositors archive data, with accepted formats and CMDI metadata.
- [Offer material to the AIATSIS Collection](https://aiatsis.gov.au/collection/donate-collection), AIATSIS. How to offer Aboriginal and Torres Strait Islander collection material to AIATSIS.
- [Obtaining a DOI](https://www.ldaca.edu.au/resources/guides/working-with-data/obtaining-a-doi/), LDaCA. Why LDaCA expects a persistent identifier, and where collections in the portal got theirs.
- [CoreTrustSeal](https://www.coretrustseal.org/), CoreTrustSeal. The certification for trustworthy data repositories, with a list of certified repositories.
