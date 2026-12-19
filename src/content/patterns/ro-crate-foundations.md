---
title: Understanding RO-Crate
type: preparation
cluster: language-data
problem: LDaCA stores, moves and publishes every collection as an RO-Crate, so you can't check, fix or build one until you understand how a crate is put together.
appliesWhen:
  - you can read JSON-LD and are ready for the format LDaCA builds on
  - you will review, convert or create crates for language collections
  - a tool reports warnings about a crate and you need to understand them
authors: [Pattern Life team]
published: 2026-12-20
related: [json-ld-foundations, ldac-profile-and-vocabulary, describe-collection-in-ro-crate, ldaca-platform-stack, data-provenance-notes]
---

## Summary

This pattern is for a postdoc or researcher who works with collections in the Language Data Commons of Australia (LDaCA). It describes what an RO-Crate (Research Object Crate) is, how its metadata file is organised, how profiles add rules on top, and why reading crates comes before writing them.

| Recommendation | Why? |
| --- | --- |
| Think of a crate as a folder of files plus one metadata file, `ro-crate-metadata.json`, that describes them. | The description travels with the data and can be read without any particular service or software. |
| Find the root dataset first: the metadata descriptor's `about` points to it, usually `./`. | The root describes the crate as a whole (its name, description, date, licence and parts), and everything else hangs off it. |
| Tell data entities (the files and folders) apart from contextual entities (the people, places, licences and languages). | Most questions about a crate are either "what is in it?" or "what is it about and who made it?", and the two kinds of entity answer them. |
| Check `conformsTo`: the base specification is declared on the metadata descriptor, and profiles such as LDaCA's on the root dataset. | A profile tells you which extra rules the crate promises to follow, and tools validate against it. |
| Read real crates before you write one, then make a tiny one and validate it. | You learn the shape of a good crate from examples, and the validator catches what you've missed. |

## Context

This pattern suits the step after [Learning JSON and JSON-LD](../json-ld-foundations/) and before [the LDaCA profile](../ldac-profile-and-vocabulary/), when you start working with crates directly.

It does not suit researchers who only describe a collection in Crate-O, which hides most of the structure. See [describing a collection in RO-Crate](../describe-collection-in-ro-crate/).

There's a trade-off between the specification and the profile. The RO-Crate specification is deliberately loose so that it fits any discipline, and the LDaCA profile tightens it for language data. Learn the general model first, because the profile only makes sense as a set of extra rules on top of it.

## Usage

**The shape of a crate:** a crate is a folder (or a zip file, or files on the web) with `ro-crate-metadata.json` at the top. Crate-O also writes `ro-crate-preview.html`, a human-readable page. The metadata file is JSON-LD with a flat `@graph`. One entry, the metadata descriptor, has the `@id` `ro-crate-metadata.json` and says which entry is the root. This cut-down example has a descriptor, a root and one file. A complete crate would also describe the licence as an entity of its own.

```json
{ "@context": "https://w3id.org/ro/crate/1.3/context",
  "@graph": [
    {"@id": "ro-crate-metadata.json", "@type": "CreativeWork",
     "about": {"@id": "./"},
     "conformsTo": {"@id": "https://w3id.org/ro/crate/1.3"}},
    {"@id": "./", "@type": "Dataset", "name": "Market day recordings",
     "description": "Two sessions recorded at a market in 2019.",
     "datePublished": "2026-12-20",
     "license": {"@id": "https://creativecommons.org/licenses/by/4.0/"},
     "hasPart": [{"@id": "session1.wav"}]},
    {"@id": "session1.wav", "@type": "File", "name": "Session 1 audio"}
  ]}
```

**Two kinds of entity:** data entities are the files (`File`) and folders (`Dataset`) that the crate contains or links to, listed from the root through `hasPart`. Contextual entities describe everything else the crate mentions, such as the speakers, the recordist, the places, the languages and the licence. They make a crate more than a file list and hold much of the provenance (see [data provenance notes](../data-provenance-notes/)).

**Versions and profiles:** at the time of writing (December 2026), the current specification is RO-Crate 1.3, published in June 2026, and many existing crates still declare 1.2. Since 1.2, a crate declares the profiles it follows with `conformsTo` on the root dataset, and each profile is described as an entity in the crate. LDaCA's profile adds the collection and object types, and the language and access terms.

**Read, then write:** open a few real crates in the RO-Crate playground, such as those your team has already made, and follow the links from the root to the files, people and licence. Then build a tiny crate for three files of your own in Crate-O, open it in the playground and fix every warning. The RO-Crate clinic helps when you get stuck.

## References

- [RO-Crate Metadata Specification 1.3](https://www.researchobject.org/ro-crate/specification/1.3/), ResearchObject.org. The current specification, covering the metadata file, data and contextual entities, and profiles.
- [Root Data Entity](https://www.researchobject.org/ro-crate/specification/1.3/root-data-entity.html), RO-Crate 1.3. The rules for the metadata descriptor and the properties the root dataset must have.
- [RO-Crate profiles](https://www.researchobject.org/ro-crate/specification/1.3/profiles.html), RO-Crate 1.3. How a crate declares the profiles it conforms to with `conformsTo`.
- [Tutorials](https://www.researchobject.org/ro-crate/tutorials), ResearchObject.org. Step-by-step introductions to writing and reading crates.
- [RO-Crate Playground](https://ro-crate.ldaca.edu.au/), LDaCA. A browser tool for exploring and validating crates, useful both for reading examples and for checking your own.
