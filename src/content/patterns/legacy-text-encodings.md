---
title: Converting legacy text to Unicode
type: technique
cluster: language-data
problem: Text files typed in the 1980s to 2000s use old character encodings and custom fonts, so the special letters of the orthography turn into the wrong characters or garbled symbols as soon as you open them on a modern computer.
appliesWhen:
  - you have plain text files from before about 2010
  - special letters look wrong, or only look right in an old font
  - you want to search, analyse or archive the texts
authors: [Pattern Life team]
published: 2026-12-22
related: [raw-data-read-only, legacy-text-structure, orthography-normalisation, reproducible-curation-workflow, language-collection-inventory]
---

## Summary

This pattern is for linguists, language workers and research software engineers who have inherited old text files in an Indigenous language. It describes how to work out which encoding each file is really in, convert it to Unicode (UTF-8) without losing any letters, and record what you did.

| Recommendation | Why? |
| --- | --- |
| Check the encoding of every file with a tool, and confirm the guess by looking at words with special letters. | Old files can be Windows-1252, MacRoman, a DOS code page or UTF-8 with or without a BOM, and one folder often mixes several. Detection tools guess, so a person has to check. |
| Find out whether the texts were typed with a custom or "hacked" font, and map those characters with someone who knows the orthography. | In a hacked font a letter such as ŋ was typed as another key (say `q` or `@`) and only looked right on screen. A detector can't see this; the text is technically fine but means the wrong thing. |
| Repair mojibake with `ftfy`, one file at a time, and keep its explanation. | Mojibake (text decoded with the wrong encoding, like `Ã©` for `é`) usually follows clear patterns, but an automatic fix can misfire on unusual letters. |
| Save every converted file as UTF-8 without a BOM and with consistent line endings, in a new folder. | UTF-8 is what archives and analysis tools expect, and a stray BOM or mixed line endings break scripts in confusing ways. |
| Write down the source encoding and any character mapping for each file. | The next person, and the archive, can see how the Unicode text was derived from the original bytes. |

## Context

This pattern suits typed stories, wordlists, school or church translations and Shoebox or Toolbox exports saved as `.txt` files. An **encoding** is the rule that turns stored bytes into characters. The same byte can mean `é` in one encoding and `Ú` in another, which is why old files go wrong.

It does not suit files that are already clean UTF-8 throughout, or scans of typed pages, which need OCR first. Word and RTF documents keep font information, so convert those with a tool that reads the fonts, such as SIL Converters.

There's a trade-off between speed and care. Most files in a corpus usually share one encoding and convert in a batch, but the odd ones out are often the most valuable early texts. Convert the batch by script, then check the exceptions by eye.

## Usage

**Detecting:** work on copies, as described in [Keeping raw data read-only](../raw-data-read-only/), and start from the file list you made when [taking stock of the language collection](../language-collection-inventory/). On Linux or macOS, `file -i *.txt` gives a quick first guess. The Python library charset-normalizer gives a better one, and this script writes it to a table you can check and correct:

```python
from pathlib import Path
from charset_normalizer import from_path

for path in sorted(Path("raw").glob("*.txt")):
    best = from_path(path).best()
    bom = path.read_bytes().startswith(b"\xef\xbb\xbf")
    print(path.name, best.encoding if best else "unknown", "BOM" if bom else "", sep="\t")
```

Open a few files of each guessed encoding and find words you know contain special letters. If they look right, the guess holds.

**Hacked fonts:** ask the people who typed or used the texts, or the language centre, which font they used. Then make a mapping table (old character, new Unicode character, example word) and have someone who knows the orthography check it. Tools such as SIL Converters and TECkit were built for exactly this kind of legacy-to-Unicode mapping.

**Converting:** decode with the confirmed encoding (Python's `utf-8-sig` codec strips a BOM), apply the mapping table and write UTF-8 with Unix line endings to a new folder. Use `ftfy.fix_and_explain()` only on files that show mojibake, and save the explanation it returns next to the output.

**Recording:** keep the script and a log with one row per file: source encoding, mapping applied and any manual decision. This is the first step of [Keeping the curation workflow in code](../reproducible-curation-workflow/). With clean Unicode text you can move on to [Untangling the structure of legacy texts](../legacy-text-structure/).

## References

- [charset-normalizer](https://charset-normalizer.readthedocs.io/en/latest/), charset-normalizer documentation. A Python library and command-line tool that guesses the encoding of a file or bytes.
- [Fixing problems and getting explanations](https://ftfy.readthedocs.io/en/latest/explain.html), ftfy documentation. Explains `fix_and_explain()`, which repairs mojibake and tells you which steps it applied.
- [SIL Converters](https://software.sil.org/silconverters/), SIL Language Technology. Tools for converting legacy-encoded documents, including SFM files from Shoebox and Toolbox, to Unicode.
- [TECkit](https://software.sil.org/teckit/), SIL Language Technology. A toolkit for encoding conversions when importing legacy data into Unicode-based applications.
- [UTF-8, UTF-16, UTF-32 and BOM](https://unicode.org/faq/utf_bom.html), Unicode Consortium. The official FAQ on Unicode encodings and the byte order mark.
