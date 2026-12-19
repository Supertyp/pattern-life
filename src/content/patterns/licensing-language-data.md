---
title: Choosing licences for language data
type: preparation
cluster: language-data
problem: Without a stated licence nobody knows what they may do with a collection, and a licence chosen out of habit can either lock it away or give away more than speakers agreed to.
appliesWhen:
  - you have settled who may access which parts of the collection
  - you're preparing to archive the collection or bring it into LDaCA
  - the collection comes with scripts or notebooks as well as data
authors: [Pattern Life team]
published: 2026-12-20
related: [consent-and-access-conditions, describe-collection-in-ro-crate, ldaca-access-control, ldaca-portal-onboarding, archive-on-zenodo]
---

## Summary

This pattern is for researchers and data stewards who decide the terms on which a language collection can be used. It describes how to pick licences for the metadata, the data and the code, and how to record them so that LDaCA can enforce them.

| Recommendation | Why? |
| --- | --- |
| Licence the metadata openly, for example under CC BY 4.0, even when the data is restricted. | People can find that the collection exists and ask for access, which LDaCA recommends. |
| Use a standard Creative Commons licence for open data, and a custom data access licence written with the data steward for authorised access. | Creative Commons licences are widely understood, but they can't say "only for community members" or "only after approval". |
| Give scripts and notebooks their own software licence, such as MIT or Apache-2.0. | Creative Commons itself advises against its licences for software. |
| For First Nations material, add Local Contexts Notices and leave room for the community to apply its own Traditional Knowledge or Biocultural Labels. | A licence deals with copyright, while Labels express the community's own protocols, such as seasonal or gender restrictions. |
| Record each licence in the RO-Crate with `license` and its `ldac:access` value (`OpenAccess` or `AuthorizedAccess`). | LDaCA reads these to decide what the portal shows and which access requests go through CADRE. |

## Context

This pattern suits collections that will go to an archive, into the LDaCA portal or onto Zenodo (see [Archiving on Zenodo](../archive-on-zenodo/)). It follows on from [Settling consent and access conditions](../consent-and-access-conditions/): each group of items with the same conditions usually gets one licence.

It does not suit working out who owns the copyright, which a licence assumes you already know. In Australia, copyright in a sound recording belongs to its "maker", typically whoever owned the recording equipment, and performers have co-owned recordings of their performances since 2005. Where it's unclear, ask your institution's copyright office before you licence anything.

There's a trade-off with non-commercial terms. CC BY-NC is popular in language archives because it rules out commercial reuse by outsiders, but it can also get in the way of a community's own language app or a publisher's textbook. Ask the community what they want rather than adding NC by default.

## Usage

**Writing a custom licence:** LDaCA's guide takes the steward through four steps: decide whether one set of conditions covers everything, group the materials (such as transcripts versus audio), define the terms (sharing, modifying, duration and citation), and set the authorisation level (click-through, invitation or application). Start from one of LDaCA's published licences, such as the two Sydney Speaks licences, and give each licence a stable web address.

**Recording it in the crate:** in LDaCA's RO-Crate profile a licence is an entity typed `ldac:DataReuseLicense`, linked from the collection, object or file it covers. A licence attached to an object overrides the collection's licence. In Crate-O or the spreadsheet template you fill in the same fields through forms or columns (see [Describing a collection in RO-Crate with Crate-O](../describe-collection-in-ro-crate/)).

```json
{
  "@id": "https://www.example.edu.au/licenses/my-collection/authorised/v1/",
  "@type": "ldac:DataReuseLicense",
  "name": "My Collection authorised access licence",
  "ldac:access": { "@id": "ldac:AuthorizedAccess" }
}
```

**What users then see:** for open items the licence is shown alongside the files. For authorised items users sign in, apply for access, and fill in the licence form in CADRE, which is the Australian Data Archive's access platform and, at the time of writing (December 2026), LDaCA's access control system. The data steward then approves or declines. Approval covers every object under that licence (see [Understanding LDaCA access control](../ldaca-access-control/)). Bringing the collection into LDaCA happens with the LDaCA team (see [Onboarding a collection to the LDaCA portal](../ldaca-portal-onboarding/)).

**Labels and Notices:** Local Contexts Notices let researchers and institutions flag that a collection has Indigenous rights and interests attached. Communities then decide whether and how to add their own Labels through the Local Contexts Hub. Put the Notice in the collection description.

## References

- [Determining access conditions](https://www.ldaca.edu.au/resources/guides/working-with-data/determining-access-conditions), LDaCA. The four-step workflow, with separate licences for metadata and data.
- [Licenses](https://www.ldaca.edu.au/resources/licenses/), LDaCA. Custom licences already used for LDaCA collections, including Sydney Speaks and AusESL.
- [About the CC licenses](https://creativecommons.org/share-your-work/cclicenses/), Creative Commons. The six licences and what BY, NC, SA and ND mean.
- [Can I apply a Creative Commons license to software?](https://creativecommons.org/faq/#can-i-apply-a-creative-commons-license-to-software), Creative Commons. Recommends established software licences for code instead.
- [About the Notices](https://localcontexts.org/notices/about-the-notices/), Local Contexts. How researchers apply Notices and communities then add their own Traditional Knowledge and Biocultural Labels.
