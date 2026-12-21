---
title: Untangling the structure of legacy texts
type: technique
cluster: language-data
problem: Old plain text files mix the language text with glosses, translations, headers, page numbers and the typist's notes, so a word list or a corpus tool counts all of it as if it were the language.
appliesWhen:
  - your text files hold more than running text in the language
  - you see backslash codes, repeated line patterns or page headers
  - you want vernacular text and translation to stay linked
authors: [Pattern Life team]
published: 2026-12-22
related: [legacy-text-encodings, orthography-normalisation, analysis-ready-text, raw-data-read-only, reproducible-curation-workflow]
---

## Summary

This pattern is for linguists, language workers and research software engineers who have converted old text files to Unicode. It describes how to recognise the structure hidden in the plain text and parse it into fields with stable IDs, so that each sentence stays linked to its gloss and translation.

| Recommendation | Why? |
| --- | --- |
| Look through a sample of files and write down every kind of line you find: markers, interlinear lines, translations, headers, page numbers, speaker or source codes and comments. | Files typed over years by different people follow different habits, and a parser built on one file will mangle the next. |
| Parse Shoebox and Toolbox exports by their standard format markers, such as `\ref`, `\tx`, `\mb`, `\ge` and `\ft`. | The markers already say what each line is, so you don't have to guess. |
| Give every text, sentence or line a stable ID, and attach the source file and line number. | Vernacular, gloss and translation stay together, and anyone can find the original line again. |
| Keep lines you can't interpret yet in their own field instead of deleting them. | A note in the margin may be a speaker's name, a date or a correction that someone can explain later. |

## Context

This pattern suits Shoebox and Toolbox exports, typed interlinear texts and stories with translations, and wordlists. **SFM** (standard format markers) is SIL's convention for these files: each field starts with a backslash code, such as `\tx` for the text line, `\mb` for morphemes, `\ge` for English glosses and `\ft` for the free translation. A line without a marker usually continues the field above.

It does not suit plain running text with nothing but paragraphs. Split that into lines or sentences and give each an ID, then move on to [Normalising the orthography](../orthography-normalisation/).

There's a trade-off in how far to go. A full interlinear model (every morpheme aligned with its gloss) is valuable but slow to get right, especially if the glossing changed over the years. Start by separating the vernacular line, the translation and everything else. You can align morphemes later from the same parsed data.

## Usage

**Surveying:** start from the Unicode copies made in [Converting legacy text to Unicode](../legacy-text-encodings/). Count the markers used in each file (a one-line `grep -o '^\\[a-z]*' *.txt | sort | uniq -c` does it) and list the patterns of unmarked files, such as "line 1 language, line 2 English, blank line". Ask someone who knows the collection what unclear codes mean, such as initials after a sentence.

**Parsing:** for SFM files, read the fields in order and start a new record at each `\ref` (or whichever marker begins a record in your files). Libraries such as the `toolbox` package for Python or NLTK's toolbox reader handle the details, but the core is short:

```python
import re
from pathlib import Path

rows, ref = [], None
for n, line in enumerate(Path("utf8/story01.txt").read_text("utf-8").splitlines(), 1):
    m = re.match(r"\\(\w+)\s?(.*)", line)
    if m:
        marker, value = m.groups()
        ref = value if marker == "ref" else ref
        rows.append({"ref": ref, "marker": marker, "text": value, "line": n})
    elif line.strip() and rows:
        rows[-1]["text"] += " " + line.strip()  # continuation of the previous field
```

**Identifiers:** build IDs from the file name and the record or line number, such as `story01-012`, and never renumber once others have used them. If the files have no record markers, use the file name and line number of the first line of each sentence.

**Checking and keeping:** print a few parsed records next to the original lines and compare them. Keep unrecognised lines with the marker `?` or a `note` field, and keep headers and page numbers as their own fields, since they help you trace the printed source. The parsing script belongs in [Keeping the curation workflow in code](../reproducible-curation-workflow/), and its output is the input to [Making analysis-ready versions of texts](../analysis-ready-text/).

## References

- [Field Linguist's Toolbox](https://software.sil.org/toolbox/), SIL Language Technology. The home of Toolbox, the successor to Shoebox, which stores lexicons and interlinear texts in standard format.
- [toolbox](https://github.com/goodmami/toolbox), Michael Wayne Goodman on GitHub. A Python library for reading Toolbox SFM files, including wrapped interlinear lines and free translations.
- [Sample usage for toolbox](https://www.nltk.org/howto/toolbox.html), NLTK. Shows NLTK's reader turning standard format files into marker and value pairs.
- [SIL Converters](https://software.sil.org/silconverters/), SIL Language Technology. Includes the Bulk SFM Converter for turning legacy-encoded Shoebox and Toolbox files into Unicode, marker by marker.
