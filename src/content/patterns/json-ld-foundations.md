---
title: Learning JSON and JSON-LD
type: preparation
cluster: language-data
problem: Every LDaCA collection is described in JSON-LD, and without knowing how it works the metadata files look like a wall of brackets full of mysterious @ signs.
appliesWhen:
  - you are about to work with RO-Crate metadata for the first time
  - you can read some code but haven't worked with linked data
  - you need to read, check or generate collection metadata with a script
authors: [Pattern Life team]
published: 2026-12-20
related: [ro-crate-foundations, shell-and-git-foundations, pin-the-environment, ldac-profile-and-vocabulary, describe-collection-in-ro-crate]
---

## Summary

This pattern is for a postdoc or researcher who needs to read and write the metadata behind LDaCA collections. It describes how to learn plain JSON first, then the handful of JSON-LD keywords that turn it into linked data, then the schema.org vocabulary, and why identifiers matter so much.

| Recommendation | Why? |
| --- | --- |
| Get comfortable with plain JSON first: objects, arrays, strings, numbers and nesting, read and written from Python. | JSON-LD is ordinary JSON, so every JSON tool and library already works on it. |
| Learn the four JSON-LD keywords you'll see everywhere: `@context`, `@id`, `@type` and `@graph`. | Together they turn a nested record into a set of described things that link to each other. |
| Give each thing a URI as its `@id` where a good one exists, and link to things by `@id` instead of repeating them. | A speaker described once and referenced everywhere stays consistent, and a shared identifier such as an ORCID iD connects your collection to others. |
| Learn the schema.org terms that RO-Crate uses: `Dataset`, `Person`, `Place`, `name`, `author`, `license` and `hasPart`. | Most of a crate is schema.org, and the LDaCA vocabulary only adds terms for language data on top. |
| Learn by reading real crates from the portal and the playground, and dip into the specification only when needed. | Real metadata shows you the patterns that matter, and the JSON-LD specification is written for implementers. |

## Context

This pattern suits the second month of a language data role, after [the shell and Git](../shell-and-git-foundations/) and setting up a [pinned environment](../pin-the-environment/), and before [RO-Crate](../ro-crate-foundations/).

It does not suit someone who only describes collections in Crate-O or the spreadsheet template. They can work without reading JSON-LD, although it helps when something looks wrong.

There's a trade-off in how deep to go. JSON-LD has expansion, compaction, framing and RDF conversion, and it is tempting to learn it all. RO-Crate deliberately uses a simple, flattened form, so for LDaCA work the four keywords and the habit of linking by `@id` cover almost everything. Go deeper only when you write tools that consume arbitrary linked data.

## Usage

**Plain JSON:** read a few metadata files with Python's built-in `json` module, and print the keys of each object. Learn to spot the difference between an object `{}` and a list `[]`, because most beginners' errors come from expecting one and getting the other.

**The keywords:** `@context` says where the meaning of the short names comes from, so that `name` means schema.org's name and not just any name. `@type` says what kind of thing an entry is. `@id` is its identifier. `@graph` is the flat list of all the entries. In RO-Crate, entries don't nest: one entry points to another with `{"@id": "…"}`, and you find the target by looking up that `@id` in the graph. This cut-down example links a dataset to its author:

```json
{
  "@context": "https://w3id.org/ro/crate/1.3/context",
  "@graph": [
    {"@id": "./", "@type": "Dataset", "name": "Market day recordings",
     "author": {"@id": "https://orcid.org/0000-0002-1825-0097"}},
    {"@id": "https://orcid.org/0000-0002-1825-0097", "@type": "Person",
     "name": "Josiah Carberry"}
  ]
}
```

**Identifiers:** a URI that someone else maintains, such as an ORCID iD for a person, is better than a local one like `#josiah`, because anyone can recognise it as the same person in another collection. Where no shared identifier exists, a local `#` identifier is fine, as long as it is used consistently. Languages work the same way: an ISO 639-3 code such as `wbp` (Warlpiri) identifies a language more reliably than its name.

**Reading real crates:** open crates in the RO-Crate playground, and look at collections in the LDaCA portal. For each entry, ask what it is (`@type`), what it's called (`@id`) and what points to it. When you meet an unfamiliar term, look it up on schema.org or in the [LDaCA vocabulary](../ldac-profile-and-vocabulary/).

## References

- [Working with JSON](https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/Scripting/JSON), MDN Web Docs. A clear beginner's introduction to JSON's structure and syntax.
- [JSON-LD: JSON for Linked Data](https://json-ld.org/), JSON-LD community. The home of JSON-LD, with a playground for trying examples and links to the W3C specification.
- [Getting started with schema.org](https://schema.org/docs/gs.html), schema.org. How schema.org types and properties describe things, and the vocabulary most of a crate uses.
- [APPENDIX: RO-Crate JSON-LD](https://www.researchobject.org/ro-crate/specification/1.3/appendix/jsonld.html), RO-Crate 1.3. How RO-Crate uses JSON-LD, including the flattened `@graph` and its context.
- [RO-Crate Playground](https://ro-crate.ldaca.edu.au/), LDaCA. A browser tool for exploring and validating crates, which is the easiest way to read real metadata.
