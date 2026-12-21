---
title: Normalising the orthography
type: technique
cluster: language-data
problem: The same word in a legacy corpus is spelt several ways, because of different spelling systems over the decades, different typists and different characters that look alike, so searches and word counts split one word into many.
appliesWhen:
  - your texts were written over many years or by several people
  - the orthography has changed, or has letters that are hard to type
  - you want to count, search or compare words across the corpus
authors: [Pattern Life team]
published: 2026-12-22
related: [legacy-text-structure, analysis-ready-text, consent-and-access-conditions, legacy-text-encodings, reproducible-curation-workflow]
---

## Summary

This pattern is for linguists, language workers and research software engineers preparing a legacy corpus for analysis. It describes how to make spelling consistent with a mapping table agreed with the community, applied by script, while keeping every original spelling.

| Recommendation | Why? |
| --- | --- |
| Normalise all text to Unicode NFC before anything else. | A letter with an accent can be stored as one character or as two, which look identical but don't match in a search. NFC stores them one way. |
| Choose one character for each letter of the orthography, as the community writes it: for example one Unicode letter for a glottal stop (often U+02BC) rather than a mix of typewriter and curly apostrophes, and `ŋ` or `ng` consistently. | Look-alike characters split a word into several entries, and some (like the curly apostrophe) are treated as punctuation by analysis tools. |
| Agree the mapping from old spellings to the current orthography with the community's language authority or language centre, and write it down as a table. | The community decides how its language is written. Linguists' and missionaries' earlier systems aren't errors to be fixed without asking. |
| Apply the table by script and keep the original form next to the normalised one. | The original shows what the writer wrote, which matters for history, dialect and checking, and the script makes the change repeatable. |
| Never "correct" a spelling by hand without recording what you changed and why. | Silent fixes can't be checked or undone, and one person's typo may be another speaker's dialect. |

## Context

This pattern suits corpora that span changes in spelling, for example a Central Australian language with a 1970s orthography that was later revised, or Pacific texts written before a standard spelling was agreed. **Unicode normalisation** puts characters into a standard stored form; **NFC** (Normalization Form C) is the composed form that the Unicode Consortium recommends for general text.

It does not suit editions where the original spelling is the point, such as a facsimile of a historical document. Keep only the Unicode-clean original there. It also doesn't apply until the encoding has been fixed, as described in [Converting legacy text to Unicode](../legacy-text-encodings/).

There's a trade-off in how much to normalise. Mapping old spellings to the current orthography helps learners and search, but it can erase differences between dialects or speakers. Keep the mapping to what the community agrees is a spelling difference, and flag the rest for discussion.

## Usage

**Finding the variants:** start from the parsed fields made in [Untangling the structure of legacy texts](../legacy-text-structure/). List every distinct character in the vernacular field with its Unicode name (Python's `unicodedata.name()` does this). Rare and look-alike characters stand out at once, such as three different apostrophes or a `ŋ` typed as `n` plus a combining mark.

**Agreeing the table:** take the character list and examples of variant spellings to the language centre or the people with authority over the language (First Languages Australia can help you find your local language program). Record each rule as a row: old form, new form, example, who agreed it and when. Be careful with rules such as `ng` → `ŋ`, which can be wrong where `n` and `g` belong to separate syllables, so test them on real words first.

**Applying it:** keep the table in a file and apply it with a script, longest patterns first:

```python
import csv, unicodedata

with open("orthography-map.tsv", encoding="utf-8") as f:
    rules = sorted(csv.DictReader(f, delimiter="\t"), key=lambda r: -len(r["old"]))

def normalise(text):
    text = unicodedata.normalize("NFC", text)
    for rule in rules:
        text = text.replace(rule["old"], rule["new"])
    return unicodedata.normalize("NFC", text)
```

Write the result into a new column next to the original, never over it. Words that need a human decision go to a review list, not into the script as one-off fixes.

**Respecting authority:** the community may also say that some words or texts shouldn't be shared or used at all. Note this and carry it into [Settling consent and access conditions](../consent-and-access-conditions/). Then go on to [Making analysis-ready versions of texts](../analysis-ready-text/).

## References

- [Normalization FAQ](https://unicode.org/faq/normalization.html), Unicode Consortium. Explains NFC and NFD and why NFC is the best form for general text.
- [UAX #15: Unicode Normalization Forms](https://www.unicode.org/reports/tr15/), Unicode Consortium. The technical standard that defines the normalisation forms.
- [Spacing Modifier Letters chart](https://www.unicode.org/charts/PDF/U02B0.pdf), Unicode Consortium. The code chart for U+02B0 to U+02FF, including U+02BC modifier letter apostrophe, often used for a glottal stop.
- [unicodedata](https://docs.python.org/3/library/unicodedata.html), Python documentation. The standard library module for character names and `normalize()`.
- [First Languages Australia](https://www.firstlanguages.org.au/), First Languages Australia. The national peak body for Aboriginal and Torres Strait Islander languages, with a guide to contacting your local language program.
