---
title: Making analysis-ready versions of texts
type: process
cluster: language-data
problem: Cleaning a legacy corpus for a word list or a corpus tool tends to overwrite the texts in place, so nobody can tell which version is which, trace a word back to its source or redo the cleaning when a rule changes.
appliesWhen:
  - you want concordances, word lists, corpus tools or NLP on old texts
  - the texts have been converted, parsed and normalised
  - others will need to check your results against the originals
authors: [Pattern Life team]
published: 2026-12-22
related: [orthography-normalisation, consent-and-access-conditions, reproducible-curation-workflow, raw-data-read-only, legacy-text-structure]
---

## Summary

This pattern is for linguists, language workers and research software engineers who want to analyse a cleaned legacy corpus. It describes how to keep each stage of cleaning as its own layer and produce a tidy, traceable table that corpus tools and scripts can read.

| Recommendation | Why? |
| --- | --- |
| Keep four layers in separate folders: original, Unicode-clean, normalised and analysis-ready. | Each layer answers a different question, and you can always step back to the one before. |
| Make the analysis layer a table with one sentence or line per row, holding an ID, the source file and line, the vernacular (original and normalised), the tokens and the translation. | Every word you count can be traced to the exact line it came from, and the translation travels with it. |
| Lowercase, strip punctuation and tokenise in the analysis layer only. | Capitals and punctuation carry meaning for readers and editors, so the earlier layers keep them. |
| Generate all layers with code from the originals, so one command rebuilds them. | When the orthography table or a parsing rule changes, you rerun instead of re-editing by hand. |
| Check the output with word-frequency lists and spot checks with a speaker or linguist. | Leftover markers, encoding errors and bad mappings show up as odd rare words, and a speaker sees problems no script can. |

## Context

This pattern suits corpora that have been through [Converting legacy text to Unicode](../legacy-text-encodings/), [Untangling the structure of legacy texts](../legacy-text-structure/) and [Normalising the orthography](../orthography-normalisation/), and that you now want to load into a concordancer, a spreadsheet, R or a Python NLP library. **Tokenising** means splitting text into words (tokens) in a defined way.

It does not suit a quick look at a single text, where a concordancer on the Unicode-clean file is enough. And it isn't a publication: an analysis table is a working tool, and the community and the archive decide what is shared.

There's a trade-off in file formats. A tab-separated (TSV) or comma-separated (CSV) table opens in almost any tool and archives well, but it flattens interlinear detail such as morpheme glosses. Keep a richer format (such as the parsed records) alongside it if you need that detail.

## Usage

**Laying out the layers:** use folders such as `01-original/` (read-only, as in [Keeping raw data read-only](../raw-data-read-only/)), `02-unicode/`, `03-normalised/` and `04-analysis/`. Each script reads one layer and writes the next, as described in [Keeping the curation workflow in code](../reproducible-curation-workflow/). Use UTF-8 and tabs, since commas appear in translations.

**Building the table:** give each row the ID from the parsing step, the source file and line number, the original vernacular, the normalised vernacular, a `tokens` column (lowercased, punctuation removed, words separated by spaces) and the free translation. Decide how to treat apostrophes and hyphens inside words with the people who know the orthography, because a glottal stop written as an apostrophe is a letter, not punctuation. Write the decisions in a README next to the table.

**Checking:** sort the word list by frequency and read the rarest words. They are where problems hide:

```python
import csv
from collections import Counter

with open("04-analysis/sentences.tsv", encoding="utf-8") as f:
    rows = list(csv.DictReader(f, delimiter="\t"))
counts = Counter(t for r in rows for t in r["tokens"].split())
for word, n in counts.most_common()[:-41:-1]:  # the 40 rarest words
    print(n, word)
```

Fix problems in the scripts or the mapping table, never in the output, then rebuild. Finally, sit down with a speaker or a linguist and go through a sample of rows next to the original lines.

**Next steps:** before you share the table or any analysis, check what speakers and the community agreed to and mark restricted texts, as described in [Settling consent and access conditions](../consent-and-access-conditions/).

## References

- [csv: CSV file reading and writing](https://docs.python.org/3/library/csv.html), Python documentation. Reading and writing comma- and tab-separated tables safely, including quoting.
- [File formats](https://www.paradisec.org.au/deposit/file-formats/), PARADISEC. Lists the text formats PARADISEC accepts for deposit, including plain text.
- [Code of Ethics for Aboriginal and Torres Strait Islander Research](https://aiatsis.gov.au/research/ethical-research/code-ethics), AIATSIS. The national code for ethical research with Aboriginal and Torres Strait Islander peoples, built on Indigenous self-determination.
- [Traditional Knowledge Labels](https://localcontexts.org/labels/traditional-knowledge-labels/), Local Contexts. Labels with which communities set their own conditions for sharing and using their knowledge.
