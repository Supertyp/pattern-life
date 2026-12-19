---
title: Profiling the skills for an LDaCA role
type: preparation
cluster: language-data
problem: A job ad that lists every LDaCA technology attracts almost nobody, and a new postdoc who tries to learn everything at once learns nothing well.
appliesWhen:
  - you are hiring a postdoc or research software engineer for a language data team
  - you are the new team member and want to know what to learn first
  - the role works with the LDaCA tools, metadata and portal
authors: [Pattern Life team]
published: 2026-12-20
related: [fair-and-care-principles, shell-and-git-foundations, json-ld-foundations, ro-crate-foundations, learn-on-a-real-collection]
---

## Summary

This pattern is for researchers who hire someone to work with the Language Data Commons of Australia (LDaCA), and for the postdoc who takes the job. It describes how to split the skills into what to ask for, what to teach and what is a bonus, and how to turn that split into selection criteria and a 90-day plan.

| Recommendation | Why? |
| --- | --- |
| Sort the skills into three groups: essential at hiring, learnable in the first three months, and nice to have. | LDaCA's standards are specialised, so asking for them up front shrinks the pool to people who already work on the project. |
| Make the essentials basic programming (usually Python), comfort with files and the command line, experience with language or humanities data, and care in working with communities. | These take longest to build, and everything specific to LDaCA rests on them. |
| Write selection criteria that ask for evidence, not tool names. | "Describe a dataset you cleaned or restructured with code" tells you more than a tick next to "RO-Crate". |
| Plan the first 90 days in the order of the foundations, ending on a real collection. | Each step builds on the one before, and working on a real collection shows quickly what is still missing. |
| Name a mentor and book regular time with the data steward and a developer. | Most of what the team knows isn't written down yet, so it is learned from the people who do the work. |

## Context

This pattern suits roles that describe, convert, publish or analyse language collections with the LDaCA tools.

It does not suit a pure front-end or infrastructure developer role. Those need web development or cloud skills at hiring, and the language data side can be learned later.

There's a trade-off between data skills and developer skills. Most LDaCA tooling is written in JavaScript and TypeScript on Node.js, while the API client, notebooks and many analysis tools are in Python. A data-focused postdoc can treat JavaScript as nice to have. Someone expected to change the tools themselves needs it as an essential.

## Usage

**The three groups:** at hiring, ask for some Python (or R) and evidence of using it on real data, everyday use of the command line and Git (or a willingness to learn them quickly), experience with language, archival or humanities data, and an understanding of research ethics. For the first three months, plan to learn [FAIR and CARE](../fair-and-care-principles/), [the shell, Git and GitHub](../shell-and-git-foundations/), [pinning your environment](../pin-the-environment/), [JSON-LD](../json-ld-foundations/), [RO-Crate](../ro-crate-foundations/), the [LDaCA profile](../ldac-profile-and-vocabulary/) and Crate-O. Nice to have: JavaScript or TypeScript, Docker, ELAN, fieldwork experience and a language other than English.

**Selection criteria:** turn each essential into one criterion that applicants can answer with an example, for instance "Demonstrated experience processing research data with code, such as Python scripts or notebooks", or "Understanding of the ethical and cultural responsibilities of working with community-owned language data". Leave the LDaCA-specific standards out and say in the ad that training is provided, which brings in good humanities coders who have never heard of RO-Crate.

**The 90-day plan:** in the first month, cover the principles, the shell and Git, and set up a working environment. In the second month, learn JSON-LD and RO-Crate by reading real crates, then the LDaCA profile, the platform stack and access control. In the third month, [learn on a real collection](../learn-on-a-real-collection/): run an existing pipeline end to end and describe a small new collection. Write the plan down and review it at 30, 60 and 90 days.

**Support around the plan:** the weekly RO-Crate clinic drop-in (on Zoom on Thursdays at the time of writing, December 2026) is a good place to bring questions. Ask the postdoc to keep a list of what confused them, because that list improves the team's documentation.

## References

- [Technologies and tools](https://www.ldaca.edu.au/resources/technologies-tools/), LDaCA. The official list of LDaCA's tools, from Crate-O and Oni to LDaCA-py, which is the map of what a new team member will meet.
- [Training and events](https://www.ldaca.edu.au/training-events/events/), LDaCA. Upcoming and recorded workshops, including data management and tool-specific sessions.
- [RO-Crate clinic drop-in](https://www.ldaca.edu.au/training-events/events/ro-crate-clinic-drop-in/), LDaCA. Details of the weekly online drop-in run by the RO-Crate community in Australia.
- [The Carpentries](https://carpentries.org/), The Carpentries. Beginner workshops in the shell, Git, Python and R that cover most of the "learnable" coding skills.
- [Glossary](https://www.ldaca.edu.au/resources/glossary/), LDaCA. Short definitions of the terms a new team member hears in the first week, from ASR to RO-Crate.
