---
title: Understanding the LDaCA platform stack
type: preparation
cluster: language-data
problem: LDaCA's software is spread across dozens of repositories in several GitHub organisations, so a new team member can't tell which part does what or how a collection gets from files to the portal.
appliesWhen:
  - you join a team that builds, runs or extends LDaCA services
  - you need to change an ingest script, the API or the portal
  - you want to work out where a problem in the portal comes from
authors: [Pattern Life team]
published: 2026-12-20
related: [ldac-profile-and-vocabulary, ldaca-access-control, ldaca-api-in-notebooks, learn-on-a-real-collection, ldaca-portal-onboarding]
---

## Summary

This pattern is for postdocs and research software engineers joining the Language Data Commons of Australia (LDaCA) or a team that uses its tools. It describes the principles behind the platform, the storage standards, the path a collection takes from files to the portal, and which repositories to read first.

| Recommendation | Why? |
| --- | --- |
| Learn the Arkisto idea first: well-described files on disk are the record, and every service is a view built on top of them. | It explains why most of the work is files and metadata, and why the search index can be rebuilt from storage. |
| Know the two storage standards: RO-Crate describes each item, and the Oxford Common File Layout (OCFL) stores and versions it. | OCFL needs no special software to read, so a repository can be re-indexed from its files and an object's history is kept when it changes. |
| Follow one collection along the whole path: ingest script, RO-Crate, OCFL storage, search index, API, portal. | Most problems are solved by finding the stage where the data stopped looking right. |
| Read the repositories in that order, and know which GitHub organisation holds them. | There are close to a hundred repositories, and older documentation mentions some that have moved or never existed. |
| Expect two generations side by side: the production portal and its API, and the newer arocapi and Oni UI stack. | Documentation and code describe both, so check which one you are working on before you change anything. |

## Context

This pattern suits a postdoc or developer in their first weeks, after the metadata foundations ([Reading the LDaCA metadata profile](../ldac-profile-and-vocabulary/)) and before [Learning on a real collection](../learn-on-a-real-collection/), where you run the pieces yourself.

It does not suit a researcher who wants their collection in the portal (see [Onboarding a collection to the LDaCA portal](../ldaca-portal-onboarding/)) or someone who only analyses the data (see [Using the LDaCA API from a notebook](../ldaca-api-in-notebooks/)). Neither needs to know how storage works.

There's a trade-off between breadth and depth. You could spend months reading every repository, but a map of the whole path plus deep knowledge of the stage your project touches is enough to start contributing.

## Usage

**The principles:** the Arkisto platform puts long-term preservation first: data stays readable on disk without any particular service running. The PILARS protocols (Protocols for Implementing Long-term Archival Repository Services) set out the same approach for language archives. In practice, an object in LDaCA is a folder with an `ro-crate-metadata.json` file, stored in an OCFL repository, and identified by an ARCP identifier of the form `arcp://name,<namespace>`.

**The data path:** a collection is prepared by a script, usually in a `corpus-tools-*` repository written for that collection, which turns the source files and metadata into RO-Crates that follow the LDaCA profile. The `oni-ocfl` library or the generic `corpus-tools-ro-crate` command writes them into an OCFL storage root. The portal's API indexes that storage for search, and the portal (Oni) shows it to users, with access to restricted files checked through CADRE (see [Understanding LDaCA access control](../ldaca-access-control/)). The generic tool's quick start shows the shape of an ingest:

```bash
# Turn a finished RO-Crate folder into an object in an OCFL repository
corpus-tools-ro-crate -r /output/ocfl-repo -d /input/ro-crate -s my-corpus
```

**Where the code lives:** at the time of writing (December 2026), the ingest scripts, the metadata tools (Crate-O, `ro-crate-excel`, `rocrate-tabular`), the profile and `ldaca-py` are in the `Language-Research-Technology` organisation on GitHub. The newer Oni UI and arocapi, which implements the RO-Crate API, have moved to the `crate-works` organisation. The Wordflow text analytics app is in `Australian-Text-Analytics-Platform`. Production currently indexes with Elasticsearch. The newer stack uses OpenSearch for search and Postgres for its database.

**Running it locally:** the arocapi README is the quickest way to see the newer stack working. With Node.js, pnpm and Docker installed, `docker compose up` starts Postgres, OpenSearch and the Oni UI, and a seed command loads sample data. Seeing your own crate appear in a local portal makes the data path concrete.

## References

- [Arkisto platform](https://arkisto-platform.github.io/), Arkisto. The principles behind LDaCA's storage.
- [Oxford Common File Layout](https://ocfl.io/), OCFL. The specification for storing and versioning digital objects.
- [Technologies](https://www.ldaca.edu.au/about/technologies/), LDaCA. How LDaCA bases its storage on RO-Crate and OCFL, informed by Arkisto.
- [corpus-tools-ro-crate](https://github.com/Language-Research-Technology/corpus-tools-ro-crate), Language Research Technology (GitHub). The generic tool that builds an OCFL repository from LDaCA crates.
- [arocapi](https://github.com/crate-works/arocapi), crate-works (GitHub). The newer RO-Crate API, with instructions for running it locally.
