---
title: Understanding LDaCA access control
type: process
cluster: language-data
problem: Much language data can't be fully open, and unless you understand how licences, sign-in and approvals fit together, you can't set up access correctly or help a user who can't see the files.
appliesWhen:
  - a collection has material that needs authorised access
  - you support users of the LDaCA portal or prepare collections for it
  - you need to explain to a data steward what their choices mean in practice
authors: [Pattern Life team]
published: 2026-12-20
related: [consent-and-access-conditions, licensing-language-data, ldaca-platform-stack, ldaca-api-in-notebooks, fair-and-care-principles]
---

## Summary

This pattern is for postdocs, support staff and data stewards working with restricted collections in the Language Data Commons of Australia (LDaCA) portal. It describes how access is decided, how a user signs in and applies, and who makes which decision.

| Recommendation | Why? |
| --- | --- |
| Think licence first: every item points to a licence, and the licence decides who may access it. | The data steward grants permission per licence, so one approval covers every object under the same licence. |
| Know the two access types, `OpenAccess` and `AuthorizedAccess`, and that authorised access ranges from a click-through to case-by-case approval. | Most collections mix them, for example open metadata with restricted recordings, and the right level depends on the material. |
| Keep sign-in and permission apart: CILogon says who you are, and CADRE decides what you may see. | Most "I can't see the files" problems are one or the other, and the fix is different. |
| Apply for access to a restricted collection yourself once, from the portal to approval. | You can then guide users through it and recognise where they get stuck. |
| Leave access decisions to the data steward, and record them in the crate. | The steward speaks for the collection and its community, and the portal can only enforce what the metadata says. |

## Context

This pattern suits anyone who makes access work: a postdoc preparing a restricted collection, someone answering user questions, or a steward. In the postdoc journey it follows [Understanding the LDaCA platform stack](../ldaca-platform-stack/).

It does not suit deciding *what* the conditions should be. That comes from consent and community agreement, and from choosing licences (see [Settling consent and access conditions](../consent-and-access-conditions/) and [Choosing licences for language data](../licensing-language-data/)). This pattern is about the mechanism that enforces those decisions.

There's a trade-off between protection and friction. Every approval step protects speakers and communities but slows down legitimate researchers. Use the lightest level that honours what was agreed: a click-through where terms of use are enough, and steward approval where each request needs judging.

## Usage

**The licence in the metadata:** each collection's crate names a licence typed `ldac:DataReuseLicense`, with `ldac:access` set to `OpenAccess` or `AuthorizedAccess`. LDaCA's guide to determining access conditions works in four steps. First, decide whether one set of conditions covers the whole collection. If it does, use two licences: an open one for the metadata and one for the data. Second, sort the materials, for example transcripts versus audio, or recordings of speakers who need extra care. Third, write the licence terms. Fourth, choose the authorisation level: none (click-through), by invitation, or by application.

**What a user sees:** a restricted item shows "You do not have permission to see these files". After logging in, the user selects *apply for access*, which opens CADRE in a new tab. CADRE (Coordinated Access for Data, Researchers and Environments) is run by the Australian Data Archive and based on the Five Safes framework: safe people, projects, settings, data and outputs. The user signs in, fills in the data licence form and waits for the steward's decision. Once it's approved, they go back to the item and select *refresh permissions*.

**Signing in:** the portal and CADRE both use CILogon. At the time of writing (December 2026), ORCID is the default identity provider, and users can choose their university through the Australian Access Federation (AAF) or eduGAIN, or use Google, GitHub or Microsoft. If someone was approved but still sees nothing, check that they signed in with the same identity they applied with.

**The data steward's role:** the steward, recorded as `accountablePerson` in the crate, sets the access conditions, identifies the copyright holder, provides the licence, approves or denies requests and reviews takedown requests. Some older pages and the API's help text still mention REMS, the previous access system. Treat those as out of date.

## References

- [Collection access](https://www.ldaca.edu.au/resources/guides/portal/collection-access/), LDaCA. Applying for access through CADRE, step by step.
- [Access policy](https://www.ldaca.edu.au/resources/guides/working-with-data/access-policy/), LDaCA. How the data steward sets conditions.
- [Determining access conditions](https://www.ldaca.edu.au/resources/guides/working-with-data/determining-access-conditions/), LDaCA. Four steps from a collection's needs to licences and authorisation levels.
- [CADRE applicant guide](https://documentation.cadre.ada.edu.au/guides/applicants/introduction), Australian Data Archive. What CADRE is, the Five Safes, and data sharing requests.
- [Login](https://www.ldaca.edu.au/resources/guides/portal/login/), LDaCA. Signing in through CILogon.
