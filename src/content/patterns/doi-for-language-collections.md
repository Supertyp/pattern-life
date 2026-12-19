---
title: Getting a DOI for a language collection
type: process
cluster: language-data
problem: A collection cited by a web address breaks when the site moves or the files are reorganised, so people can't find it, credit it or tell which version a study used.
appliesWhen:
  - the collection is ready to be archived or shared
  - you want people to cite the collection and credit its contributors
  - you plan to offer the collection to the ldaca portal
authors: [Pattern Life team]
published: 2026-12-20
related: [choose-a-language-archive, ldaca-portal-onboarding, describe-collection-in-ro-crate, archive-on-zenodo]
---

## Summary

This pattern is for researchers and data stewards who need a persistent identifier for a language collection. It describes where to get a DOI (a Digital Object Identifier, a permanent link that always leads to a page about the data), what level to assign it to, and how to handle new versions.

| Recommendation | Why? |
| --- | --- |
| Get the DOI from the archive or repository that holds the collection: your institution's library or repository, PARADISEC, or Zenodo if nothing else fits. | LDaCA requires a persistent identifier but doesn't mint DOIs, and the organisation that keeps the data is the one that can keep the DOI's landing page up to date. |
| Decide which level gets a DOI before you register any: usually the whole collection, and individual items only if people will cite them separately. | Changing levels later leaves a tangle of identifiers, and citations end up pointing at different things. |
| Agree how you'll handle versions: update the metadata for small corrections, and register a new DOI, linked to the old one, for major changes. | Someone who cited the 2026 release can still find exactly what they used, and new users find the latest version. |
| Put the DOI into the RO-Crate and into a ready-made citation, written as a full `https://doi.org/` link. | Tools, the LDaCA portal and readers pick it up in one place, and a full link can be clicked and recognised as a DOI. |
| Keep the landing page accurate when the collection moves, changes access conditions or gains a new home such as the LDaCA portal. | A DOI is only as persistent as the page it resolves to, and keeping that up to date is the data steward's job. |

## Context

This pattern suits a collection that is finished enough to be cited, held by an organisation that has committed to keep it, as chosen in [Choosing a language archive](../choose-a-language-archive/).

It does not suit work in progress that changes daily, or a collection that already has a persistent identifier from an archive. LDaCA accepts an existing identifier if you already follow a consistent practice, so don't add a second DOI for the same thing.

There's a trade-off in granularity. A single collection DOI is simple to cite and maintain, but it can't point at one recording. PARADISEC registers DOIs right down to individual files, which suits archives with item-level catalogues, but it means many more identifiers to keep consistent. For most researchers, one collection DOI plus stable item identifiers in the crate is enough.

## Usage

**Finding the right registrar:** LDaCA suggests starting with the custodial organisation (the university or research body that funded, approved or has an interest in the project), usually its library. Many Australian universities and public research bodies mint DataCite DOIs through the ARDC's DOI service. In the LDaCA portal, for example, the La Trobe Corpus of Spoken Australian English carries a DOI from La Trobe's repository, and Sydney Speaks one from the ANU Library. If the data hasn't been published anywhere and no organisation fits, deposit it in Zenodo (see [Archiving on Zenodo](../archive-on-zenodo/)), whose landing page can link to the data in LDaCA.

**Handling versions:** DataCite's guidance is to update the metadata and the version number for minor changes, and to register a new DOI for major ones, linking the two with "IsNewVersionOf" and "IsPreviousVersionOf". Zenodo does this for you: each new version gets its own DOI and is linked to the others. Decide in advance what counts as major, such as adding sessions.

**Using the DOI:** record it in the collection's RO-Crate (see [Describing a collection in RO-Crate with Crate-O](../describe-collection-in-ro-crate/)) and in the citation text, give it to LDaCA during [Onboarding a collection to the LDaCA portal](../ldaca-portal-onboarding/), and add it to your ORCID record. Once the collection is in the portal, ask the registrar to add the portal link to the landing page.

## References

- [Obtaining a DOI](https://www.ldaca.edu.au/resources/guides/working-with-data/obtaining-a-doi/), LDaCA. Why LDaCA asks for a persistent identifier, with examples from La Trobe and the ANU and advice on Zenodo.
- [Versioning](https://support.datacite.org/docs/versioning), DataCite. When to update DOI metadata and when to register a new DOI, and how to link versions.
- [ARDC DataCite DOI service](https://ardc.edu.au/services/ardc-identifier-services/ardc-datacite-doi-service/), Australian Research Data Commons. The service through which Australian organisations mint DataCite DOIs.
- [Manage versions](https://help.zenodo.org/docs/deposit/manage-versions/), Zenodo. How new versions of a Zenodo record get their own DOI and stay linked.
- [DataCite DOI Display Guidelines](https://support.datacite.org/docs/datacite-doi-display-guidelines), DataCite. Why DOIs should be shown as full `https://doi.org/` links.
