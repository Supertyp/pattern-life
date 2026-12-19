---
title: Learning on a real collection
type: process
cluster: language-data
problem: Reading about RO-Crate, OCFL and the portal only goes so far, and a new team member who never runs the whole process stays unsure what each piece is for.
appliesWhen:
  - you are in your first months on an LDaCA or similar language data team
  - you supervise or onboard a new team member
  - the team's documentation is patchy or still in draft
authors: [Pattern Life team]
published: 2026-12-20
related: [ldaca-role-skills-profile, describe-collection-in-ro-crate, ldaca-platform-stack, reproducible-curation-workflow, notebooks-in-git]
---

## Summary

This pattern is for a postdoc joining a Language Data Commons of Australia (LDaCA) team, and for the researcher who supervises them. It describes how to learn by doing: rebuild a small existing collection, then make a crate for a new one, with people to ask and a record of what was confusing.

| Recommendation | Why? |
| --- | --- |
| Pick a small, open collection that's already in the portal and has its own `corpus-tools-*` repository. | You have a known good result to compare against, and no sensitive material to worry about. |
| Rebuild it end to end on your own machine, from source files to crates to OCFL storage, and look at the result at each stage. | Running every step once teaches you more about how the parts fit than reading about them. |
| Then describe a small new collection yourself, with the data steward reviewing it. | Copying stops and deciding starts: you meet the real questions about structure, people and licences. |
| Book regular time with the data steward and a developer, and use the weekly RO-Crate clinic. | The steward knows the collections and their governance, the developer knows the code, and the clinic answers questions neither of them can. |
| Keep a log of everything that confused you, and turn each entry into a documentation fix or an issue. | A newcomer sees gaps that the team no longer notices, and small fixes are a safe first contribution through Git. |

## Context

This pattern suits the end of the postdoc journey, once the foundations and the platform overview are in place (see [Understanding the LDaCA platform stack](../ldaca-platform-stack/)). For a hiring researcher, it's the practical heart of the first 90 days in [Profiling the skills for an LDaCA role](../ldaca-role-skills-profile/): plan the collection, the pairing sessions and the expected outputs before the person starts.

It does not suit practising on restricted or culturally sensitive recordings. Learn on open material, and come to sensitive collections once you understand the tools and the governance around them.

There's a trade-off with time. Weeks spent rebuilding something that already exists produce no new collection, but a postdoc who has run the whole process once works faster and makes fewer mistakes afterwards.

## Usage

**Choosing the collection:** look in the LDaCA GitHub organisation for a `corpus-tools-*` repository whose collection is small and open in the portal. The Farms to Freeways oral history collection is a good size, and its repository documents how the transcripts were prepared. The `corpus-tools-example-plays` repository shows the spreadsheet route with `rocxl`. Check the licence in the portal first, and confirm with the data steward that the collection is suitable to practise on.

**Running it end to end:** fork and clone the repository, install its dependencies and run the build, writing to a scratch OCFL folder on your laptop rather than to any shared storage. Open the resulting `ro-crate-metadata.json` in the [RO-Crate Playground](https://ro-crate.ldaca.edu.au/) and compare it with the same collection in the portal. If you can, load it into a local portal with the arocapi development setup. Commit your run script and notes to your fork as you go (see [Keeping notebooks in Git](../notebooks-in-git/)).

**Making a new crate:** take a handful of recordings, for example five sessions from your team's own fieldwork that the speakers have agreed can be used, and describe them in Crate-O in the Comprehensive Collection mode (see [Describing a collection in RO-Crate with Crate-O](../describe-collection-in-ro-crate/)). Keep each cleaning step as a script, as in [Keeping the curation workflow in code](../reproducible-curation-workflow/). Ask the data steward to review the crate as if it were a real deposit.

**Recording and improving:** keep the confusion log in a dated plain file and go through it weekly with your supervisor or developer. Fix what you can: a broken link, a missing README step, an undefined term. At the time of writing (December 2026), LDaCA's data wrangling guides describe themselves as an early draft, so there is plenty to improve. Open an issue for anything you can't fix yourself.

## References

- [corpus-tools-farms-to-freeways](https://github.com/Language-Research-Technology/corpus-tools-farms-to-freeways), Language Research Technology (GitHub). Ingest scripts for a small oral history collection.
- [RO-Crate clinic drop-in](https://www.ldaca.edu.au/training-events/events/ro-crate-clinic-drop-in/), LDaCA. A weekly online drop-in for RO-Crate questions.
- [RO-Crate Playground](https://ro-crate.ldaca.edu.au/), LDaCA. A browser tool for exploring and checking RO-Crates.
- [Crate-O RO-Crate creation](https://www.ldaca.edu.au/resources/guides/crate-o/ro-crate-creation/), LDaCA. Describing a folder of files in Crate-O, step by step.
- [Language Data Wrangling Guides](https://language-research-technology.github.io/language-data-wrangling-guides/), Language Research Technology. Early-draft guides to preparing language data.
