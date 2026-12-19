---
title: Tidying ELAN files
type: technique
cluster: language-data
problem: ELAN files made over years by different people point to media in places that no longer exist and use different tier names for the same thing, so nobody can process or archive them as a set.
appliesWhen:
  - you have more than a handful of ELAN (.eaf) transcriptions
  - several people transcribed, or your own habits changed over time
  - you plan to archive, convert or analyse the files with scripts
authors: [Pattern Life team]
published: 2026-12-20
related: [language-collection-inventory, raw-data-read-only, archival-audio-files, reproducible-curation-workflow, describe-collection-in-ro-crate]
---

## Summary

This pattern is for researchers and research assistants preparing a set of ELAN transcriptions for an archive or for analysis. It describes how to find and fix the common problems (broken media links, inconsistent tiers and stray files) before you describe the collection.

| Recommendation | Why? |
| --- | --- |
| Work on copies and keep the original `.eaf` files untouched. | A batch fix can go wrong, and the originals are the record of the transcribers' work. |
| Store each `.eaf` next to its `.wav`, with the same base name and a relative media path. | An absolute path such as `C:\Users\anna\Fieldwork\rec12.wav` breaks as soon as the files move, and archives pair transcription and media by name. |
| Agree one set of tier names, linguistic types and parent tiers for the collection, and write it down. | Scripts, archive players and future readers need to know which tier holds the transcription and which the translation. |
| Check the whole collection with a script, and fix what it reports with a script where you can. | Opening hundreds of files by hand misses things, and a script gives you a report you can run again after every fix. |
| Leave ELAN preference (`.pfsx`) and backup files out of what you deposit. | They hold one user's display settings and aren't needed by anyone else. |

## Context

This pattern suits collections of ELAN transcriptions, from a single project's 40 files to a language centre's thousands. In ELAN, annotations sit on layers called **tiers**, and each tier has a **linguistic type** that says how it relates to its parent tier (for example, a translation that refers to a transcription).

It does not suit files you will deposit exactly as they are and never process. PARADISEC, for example, accepts `.eaf` files as they are, ideally named after their media file. Even then, fix the media paths and names, because that is cheap and makes the deposit usable.

There's a trade-off with tier names. Harmonising them makes the collection consistent, but it also changes the transcribers' files. Rename tiers and fix paths, but don't restructure tier hierarchies or edit annotation text unless you need to, and keep a table that maps every old tier name to the new one.

## Usage

**Running the check:** take the file list from [Taking stock of a language collection](../language-collection-inventory/) and install pympi-ling, a Python library for reading ELAN and Praat files. This script reports files without a relative media path and lists every tier with its linguistic type. Paste the output into a spreadsheet and sort it, and the variants (`Transcription`, `tx`, `trans@AB`) stand out at once.

```python
from pathlib import Path
import pympi  # pip install pympi-ling

for path in sorted(Path("eaf").glob("*.eaf")):
    eaf = pympi.Elan.Eaf(str(path))
    for media in eaf.media_descriptors:
        if not media.get("RELATIVE_MEDIA_URL"):
            print(path.name, "absolute media path only:", media["MEDIA_URL"])
    for tier in eaf.get_tier_names():
        ltype = eaf.get_parameters_for_tier(tier)["LINGUISTIC_TYPE_REF"]
        print(path.name, tier, ltype, sep="\t")
```

**Fixing:** write the agreed tier scheme as a short table (tier name, linguistic type, parent and what goes in it), then rename tiers and rewrite media paths with a script that reads from the copies of the originals and writes to a new folder (see [Keeping raw data read-only](../raw-data-read-only/)). Keep that script with the collection, because it documents exactly what changed (see [Keeping the curation workflow in code](../reproducible-curation-workflow/)). Fix the few odd files by hand in ELAN, then run the check again until it's clean.

**Pairing with media:** make sure every `.eaf` has its recording beside it, in the archival format described in [Keeping archival audio masters](../archival-audio-files/). A transcription of an MP3 should be repointed to the WAV master only if the timings match, so check a few annotations by listening.

**Documenting:** the tier table becomes part of the collection's description. When you [describe the collection in RO-Crate](../describe-collection-in-ro-crate/), each `.eaf` is a file marked as an annotation of its WAV.

## References

- [ELAN](https://archive.mpi.nl/tla/elan), Max Planck Institute for Psycholinguistics. The ELAN home page, with downloads, the manual and the EAF format documentation.
- [pympi-ling](https://pypi.org/project/pympi-ling/), PyPI. The Python library for reading and editing ELAN and Praat annotation files used in the check above.
- [Online ELAN file player in the PARADISEC collection](https://www.paradisec.org.au/blog/2026/05/online-elan-file-player-in-the-paradisec-collection/), PARADISEC. Shows why file naming and tier structure matter when an archive presents thousands of ELAN files.
- [Managing collection metadata in spreadsheets](https://www.ldaca.edu.au/resources/guides/convert-spreadsheet), LDaCA. Notes that ELAN files can hold relative or absolute media paths and that the preferences file isn't needed.
