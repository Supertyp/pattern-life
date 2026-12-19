---
title: Keeping the curation workflow in code
type: process
cluster: language-data
problem: Collections get cleaned, renamed and converted by hand over months, so nobody can say later exactly what was done to the original recordings and transcriptions, or redo it when a new session arrives or a mistake turns up.
appliesWhen:
  - you clean, convert or rename more than a few files
  - the collection will grow or be corrected after the first release
  - someone else will have to check or take over the work
authors: [Pattern Life team]
published: 2026-12-20
related: [elan-file-hygiene, describe-collection-in-ro-crate, functions-out-of-notebooks, pin-the-environment, data-provenance-notes]
---

## Summary

This pattern is for researchers and research software engineers who prepare a language collection for archiving or for LDaCA. It describes how to keep every cleaning and conversion step as code that runs from the untouched raw files to the finished RO-Crate, so the whole collection can be rebuilt with one command.

| Recommendation | Why? |
| --- | --- |
| Never edit the raw files: have scripts read them and write results to a separate working folder. | You can always go back to the originals, and a bad fix costs you a rerun, not a lost recording. |
| Turn each step (checking ELAN files, fixing them, making access copies, building metadata) into a numbered script or notebook, and add one script that runs them all in order. | Anyone can see what was done and in what order, and rebuild everything after a correction. |
| Move shared code into functions, and pin the versions of Python and the packages you use. | The same fix is applied the same way everywhere, and the workflow still runs next year. |
| Keep the scripts in Git, and write down manual steps you couldn't automate in the README. | The history shows when and why each change was made, and the honest notes stop others guessing. |
| Write a short report (a CSV or log) from each check, and keep it with the outputs. | You have evidence of what was found and fixed, which a data steward or archive can review. |

## Context

This pattern suits collections that need real processing, such as fixing ELAN media paths, renaming files to a common scheme, converting transcriptions to CSV or generating MP3 access copies, as in [Tidying ELAN files](../elan-file-hygiene/).

It does not suit one-off look-ups or a few metadata corrections made by hand in Crate-O. Writing a script for a five-minute edit is more work than it saves, as long as you note the edit.

There's a trade-off between speed now and repeatability later. Doing a fix by hand is quicker the first time, but collections rarely stay finished: a speaker withdraws consent, a new session turns up or a tier name was missed. Code pays off on the second run.

## Usage

**Laying it out:** keep raw files read-only (see [Keeping raw data read-only](../raw-data-read-only/)), and give the project `raw/`, `work/`, `scripts/` and `reports/` folders. Number the scripts in the order they run. Put repeated logic, such as reading tiers with pympi-ling, in a small module (see [Moving functions out of notebooks](../functions-out-of-notebooks/)), and pin the environment (see [Pinning the environment](../pin-the-environment/)). A runner script makes the order explicit:

```bash
#!/usr/bin/env bash
# Rebuild everything from the read-only raw files
set -euo pipefail
python scripts/01_check_eaf.py raw/ reports/eaf-check.csv
python scripts/02_fix_eaf_paths.py raw/ work/eaf/
python scripts/03_make_access_mp3.py raw/ work/audio/
python scripts/04_inventory_to_template.py inventory.xlsx work/
```

**Learning from LDaCA:** LDaCA's own `corpus-tools-*` repositories, one per collection, show how its team does this. Each holds a README, an install step and a `make` command that takes the source data and writes RO-Crate objects into an OCFL repository (a standard folder layout for preserved, versioned objects). `corpus-tools-farms-to-freeways` also documents in its README the steps that were done by hand, which is a good habit to copy.

**Recording provenance:** the scripts are your record of what happened, so commit them alongside short notes on where each source came from (see [Recording data provenance](../data-provenance-notes/)). Mention the workflow repository in the collection's description in [Describing a collection in RO-Crate with Crate-O](../describe-collection-in-ro-crate/), so future users can find it.

## References

- [corpus-tools-farms-to-freeways](https://github.com/Language-Research-Technology/corpus-tools-farms-to-freeways), GitHub. A worked LDaCA corpus build with a `make` command and notes on the manual PDF-to-CSV steps.
- [corpus-tools-cooee](https://github.com/Language-Research-Technology/corpus-tools-cooee), GitHub. Builds the COOEE corpus from a spreadsheet and RO-Crate, and validates the result.
- [corpus-tools-ro-crate](https://github.com/Language-Research-Technology/corpus-tools-ro-crate), GitHub. LDaCA's generic tool for turning an LDaCA-profile RO-Crate into an OCFL repository.
- [pympi-ling](https://pypi.org/project/pympi-ling/), PyPI. The Python library for reading and writing ELAN and Praat files in your scripts.
- [Version Control with Git](https://swcarpentry.github.io/git-novice/), Software Carpentry. A beginner's lesson on keeping scripts and their history in Git.
