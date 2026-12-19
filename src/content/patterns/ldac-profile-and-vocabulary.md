---
title: Reading the LDaCA metadata profile
type: technique
cluster: language-data
problem: A plain RO-Crate says almost nothing about language data, so without the LDaCA profile's types and terms the portal can't show a collection's structure, its kind of language material or who may access it.
appliesWhen:
  - you already know the basics of JSON-LD and RO-Crate
  - you describe, check or repair crates for the LDaCA portal
  - you write scripts that create or read LDaCA metadata
authors: [Pattern Life team]
published: 2026-12-20
related: [ro-crate-foundations, json-ld-foundations, describe-collection-in-ro-crate, licensing-language-data, ldaca-platform-stack]
---

## Summary

This pattern is for postdocs, developers and metadata specialists who work with crates for the Language Data Commons of Australia (LDaCA). It describes how to read the LDaCA RO-Crate profile, which types and `ldac:` terms matter most, and where the profile's sources live.

| Recommendation | Why? |
| --- | --- |
| Start with the structure: the collection is a `RepositoryCollection`, each item (such as a recording session) is a `RepositoryObject`, and its files are `File`s, linked with `pcdm:memberOf` and `hasPart`. | The portal builds its Collection, Object and File views from these links, and objects must have `pcdm:memberOf`. |
| Learn the handful of `ldac:` terms that carry most of the meaning: `communicationMode`, `linguisticGenre`, `materialType`, `annotationOf`, and `subjectLanguage` versus `inLanguage`. | They drive the portal's filters and let a transcript be found together with the recording it describes. |
| Fill the required properties of the root dataset: `accountablePerson` (the data steward), `author`, `publisher`, `dct:rightsHolder` and a `license` with its `ldac:access` value. | Citation and access control depend on them, and Crate-O flags missing ones when it saves. |
| Choose a bundled crate or distributed crates deliberately. | The profile recommends one bundled crate for a stable, finished collection, and one crate per object while a collection is still changing. |
| Read the profile with a real crate open beside it, and treat the `ldac-profile` repository as the source. | The profile is still a draft, and the tools are built from the repository's definitions. |

## Context

This pattern suits anyone who works with LDaCA metadata at the level of the JSON: checking a tool's output, writing an ingest script, or answering "why doesn't this show up in the portal?". It follows [Understanding RO-Crate](../ro-crate-foundations/) in the postdoc journey.

It does not suit a researcher who just wants to describe their own collection: Crate-O's "Language Data Commons Comprehensive Collection" mode applies the profile for you (see [Describing a collection in RO-Crate with Crate-O](../describe-collection-in-ro-crate/)), and the profile itself says it is written for tool developers and metadata specialists, not for typing JSON-LD by hand.

There's a trade-off in how deeply to learn it. The profile is a draft, so memorising every property is wasted effort, but the core structure and the licence terms are stable enough to learn well. Learn those first, and look the rest up when a real crate needs it.

## Usage

**Profile, vocabulary and mode:** three related things are easy to confuse. The [profile](https://w3id.org/ldac/profile) is the human-readable rulebook: which types and properties a crate needs. The [vocabulary](https://w3id.org/ldac/terms), also called the schema, defines what each `ldac:` term means. A Crate-O *mode* is a JSON file of rules, built from them, that drives the editor and its warnings. Many `ldac:` terms, such as the roles `ldac:speaker` and `ldac:transcriber`, update the older OLAC (Open Language Archives Community) vocabularies.

**One object, two entities:** this excerpt from a crate's `@graph` describes one recording session in a bundled collection crate, whose root dataset (`./`) is the `RepositoryCollection`, plus the ELAN transcription that annotates its WAV file.

```json
{ "@id": "#session-007",
  "@type": ["Dataset", "RepositoryObject"],
  "conformsTo": { "@id": "https://w3id.org/ldac/profile#Object" },
  "pcdm:memberOf": { "@id": "./" },
  "ldac:communicationMode": { "@id": "ldac:SpokenLanguage" },
  "hasPart": [{ "@id": "session-007.wav" }, { "@id": "session-007.eaf" }] },
{ "@id": "session-007.eaf",
  "@type": "File",
  "ldac:materialType": { "@id": "ldac:Annotation" },
  "ldac:annotationOf": { "@id": "session-007.wav" } }
```

**Licence and access terms:** the root dataset's `license` points to a licence entity typed `ldac:DataReuseLicense`. Its `ldac:access` is either `OpenAccess` or `AuthorizedAccess`, and `ldac:authorizationWorkflow` says how permission is given, for example by agreeing to terms. This is where the portal reads the access conditions it enforces (see [Choosing licences for language data](../licensing-language-data/) and [Understanding LDaCA access control](../ldaca-access-control/)).

**Where the sources live:** at the time of writing (December 2026), the profile and the vocabulary are generated from the `ldac-profile` repository on GitHub with a tool called ro-crate-masp. The profile text is in `masp-profile/profile-text.md`, and the profile also downloads as JSON-LD and Excel. The Crate-O modes are in the `ro-crate-modes` repository. To check your understanding, open a crate in the [RO-Crate Playground](https://ro-crate.ldaca.edu.au/) and find each entity's type and links.

## References

- [Language Data Commons RO-Crate Profile](https://w3id.org/ldac/profile), LDaCA. The draft profile: types, bundled and distributed crates, required properties and access terms.
- [Language Data Commons Schema](https://w3id.org/ldac/terms), LDaCA. The vocabulary that defines every `ldac:` class and property.
- [ldac-profile](https://github.com/Language-Research-Technology/ldac-profile), Language Research Technology (GitHub). The source files and build scripts for the profile and the schema.
- [Metadata for Language Data](https://ldaca.gitbook.io/metadata-for-language-data), LDaCA (GitBook). A plain-language guide to the metadata terms.
- [Crate-O general information](https://www.ldaca.edu.au/resources/guides/crate-o/general/), LDaCA. How schemas, modes and profiles fit together.
