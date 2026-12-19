---
title: Working from the FAIR and CARE principles
type: preparation
cluster: language-data
problem: LDaCA's tools and rules (identifiers, licences, data stewards, metadata profiles) look like arbitrary bureaucracy until you see the principles they come from.
appliesWhen:
  - you are new to a language data team or to research data management
  - you are deciding how a collection should be described, licensed or shared
  - the collection includes Aboriginal and Torres Strait Islander or other community-owned material
authors: [Pattern Life team]
published: 2026-12-20
related: [ldaca-role-skills-profile, consent-and-access-conditions, licensing-language-data, ldaca-access-control, shell-and-git-foundations]
---

## Summary

This pattern is for anyone who joins a language data team or prepares a collection for the Language Data Commons of Australia (LDaCA). It describes the two sets of principles that LDaCA says underpin its work, FAIR and CARE, and how to use them to explain, and make, everyday decisions.

| Recommendation | Why? |
| --- | --- |
| Learn FAIR as four groups of concrete practices: Findable, Accessible, Interoperable and Reusable. | Each letter maps to something you will actually do, such as getting a persistent identifier, using a shared vocabulary or attaching a licence. |
| Learn CARE at the same time as FAIR, not as an add-on: Collective benefit, Authority to control, Responsibility and Ethics. | FAIR is about making data usable. CARE asks who benefits and who decides, which matters for most collections of Indigenous languages. |
| Remember that "accessible" doesn't mean "open". | FAIR allows sign-in and permission where needed, and asks that metadata stays available even when the data is restricted. |
| Trace each design decision back to a principle, and ask which one when you're unsure. | You understand the rules instead of memorising them, and can choose sensibly where no rule exists yet. |
| When openness and community authority pull in different directions, let the community decide. | CARE puts Indigenous Peoples' rights and wellbeing first at every stage, and LDaCA adopts it to complement FAIR. |

## Context

This pattern suits the first weeks in a language data role, after you have looked at the [skills profile](../ldaca-role-skills-profile/), and any later moment when a decision about description, access or licensing feels arbitrary.

It does not suit legal questions. The principles don't tell you who owns copyright in a recording, or what a consent form allowed. For those, follow [consent and access conditions](../consent-and-access-conditions/) and LDaCA's governance guidance, and ask your institution's research office.

There's a trade-off between reach and control. Open access gives the widest reuse and is the easiest to make FAIR. Authorised access takes more work from data stewards and users, but it is often the only way a community will agree to share a collection at all. A restricted collection with rich public metadata is still findable, which beats sharing nothing.

## Usage

**FAIR in LDaCA terms:** *Findable* is the persistent identifier (often a DOI) that LDaCA asks for before it takes a collection, plus rich metadata indexed in the portal. *Accessible* is retrieval through a standard web API, with sign-in and licences where needed. *Interoperable* is describing everything in RO-Crate with schema.org and the LDaCA vocabulary, rather than in a format of your own (see [Learning JSON and JSON-LD](../json-ld-foundations/)). *Reusable* is a clear licence, provenance and community standards, so a reader decades from now knows what they may do with the data and where it came from.

**CARE in LDaCA terms:** *Authority to control* is why a named data steward sets the access conditions with the community, rather than the technical team. *Responsibility* and *Collective benefit* are why you share how the data is used with the communities it came from, and why their benefit counts when you decide what to make available. *Ethics* is why sensitive material, such as recordings of people who have died or restricted knowledge, is handled case by case. LDaCA's [access control](../ldaca-access-control/) puts these decisions into practice through licences.

**A habit for design decisions:** when you meet a rule, such as "every collection needs a licence" or "metadata is public even when the data isn't", name the principle behind it. In design discussions, ask "which principle does this serve?" If the answer is none, question the rule. If the answer is CARE, remember that the community's view outranks convenience.

**Reading further:** read the original FAIR paper once, then LDaCA's guidance for data governance decisions, which turns both sets of principles into questions about a real collection.

## References

- [Principles](https://www.ldaca.edu.au/about/principles/), LDaCA. LDaCA's own summary of FAIR and CARE and why it adopts both for language collections.
- [The FAIR Guiding Principles for scientific data management and stewardship](https://doi.org/10.1038/sdata.2016.18), Scientific Data (Wilkinson et al., 2016). The original paper that defines the FAIR principles.
- [The CARE Principles for Indigenous Data Governance](https://www.gida-global.org/careprinciples), Global Indigenous Data Alliance. The authors' own explanation of collective benefit, authority to control, responsibility and ethics.
- [Guidance for data governance decisions and licensing](https://www.ldaca.edu.au/resources/guides/working-with-data/guidance-for-data-governance-decisions/), LDaCA. Questions for reflection that apply FAIR, CARE and copyright to a real collection.
- [Making data FAIR](https://ardc.edu.au/resource-hub/making-data-fair/), Australian Research Data Commons. The ARDC's practical introduction to FAIR data in Australia.
