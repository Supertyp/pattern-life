---
title: Learning the shell, Git and GitHub first
type: preparation
cluster: language-data
problem: LDaCA's tools run from the command line and its code lives on GitHub, so a new team member who can't use either gets stuck before the interesting work starts.
appliesWhen:
  - you have basic coding skills but mostly work in a notebook or a graphical editor
  - you are joining a team whose code is shared through GitHub
  - you need to run scripts on collections of hundreds or thousands of files
authors: [Pattern Life team]
published: 2026-12-20
related: [ldaca-role-skills-profile, notebooks-in-git, pin-the-environment, sensitive-data-in-notebooks, learn-on-a-real-collection]
---

## Summary

This pattern is for a postdoc or researcher with basic coding skills who joins a team that builds or uses the LDaCA tools. It describes the first technical foundation to learn: the command line (the shell), version control with Git, and the GitHub workflow of branches, pull requests and issues.

| Recommendation | Why? |
| --- | --- |
| Learn the shell first: moving between folders, listing, copying and renaming files, wildcards, pipes and running a script. | Language collections are folders of many files, and the LDaCA packaging tools are command-line programs. |
| Learn Git on your own computer before GitHub: `init`, `add`, `commit`, `log`, `diff` and `.gitignore`. | Once you understand commits, GitHub becomes a place to share them rather than a puzzle in itself. |
| Then learn the GitHub workflow: clone, make a branch, open a pull request and file issues. | LDaCA's code is on GitHub, and changes there are proposed, reviewed and discussed this way. |
| Keep data, credentials and personal information out of repositories from the first commit. | Git keeps everything forever, and language data often carries consent and access conditions. |
| Practise on the team's real repositories within the first few weeks. | Reading and running real code shows you the team's habits faster than any tutorial. |

## Context

This pattern suits the first month of a language data role, straight after the [skills profile](../ldaca-role-skills-profile/) and the principles. It is also useful to researchers who want to run the curation scripts themselves.

It does not suit someone who already uses Git and the shell daily. Skip to [pinning your environment](../pin-the-environment/) and the metadata foundations.

There's a trade-off between graphical tools and the command line. GitHub Desktop and the Git panel in VS Code or JupyterLab are friendlier, and many experienced people use them every day. But READMEs, error messages and colleagues' instructions are written as shell commands, so learn the commands first and then use whichever interface you like.

## Usage

**The shell:** work through the Software Carpentry shell lesson or the Library Carpentry version, which is written for librarians. On Windows, use Git Bash or the Windows Subsystem for Linux, so the commands match what colleagues use. Practise on a copy of a collection folder: count the `.eaf` and `.wav` files, find the ones without a partner, and rename a batch safely. Never practise on the only copy of the originals.

**Git locally:** the Software Carpentry Git lesson covers the basics. The habits that matter most are small commits with messages that say why ("Use relative media paths in ELAN files", not "fixes"), checking `git status` and `git diff` before committing, and adding a `.gitignore` before the first commit. If you work in notebooks, follow [keeping notebooks in Git](../notebooks-in-git/) as well.

**GitHub:** most LDaCA code is in the Language-Research-Technology organisation, and the portal and API code is in crate-works (at the time of writing, December 2026). Clone a repository, make a branch for each change, push it and open a pull request with a short description of what it changes and why. Use issues to report bugs and confusing documentation, and to ask questions in public, so the answer helps the next person. GitHub's Hello World guide walks through the whole loop in one short exercise.

**Keeping things out:** before you commit, check that no recordings, transcripts with personal details, API keys or `.env` files are staged. See [sensitive data in notebooks](../sensitive-data-in-notebooks/). Data belongs in a storage area or archive, and the repository holds the code that processes it.

## References

- [The Unix Shell](https://swcarpentry.github.io/shell-novice/), Software Carpentry. A beginner's lesson on files, wildcards, pipes, loops and shell scripts.
- [Version Control with Git](https://swcarpentry.github.io/git-novice/), Software Carpentry. A beginner's lesson on commits, history, `.gitignore`, remotes and collaborating.
- [The Unix Shell](https://librarycarpentry.github.io/lc-shell/), Library Carpentry. A lesson that introduces librarians to the shell, and suits humanities researchers just as well.
- [Hello World](https://docs.github.com/en/get-started/using-github/hello-world), GitHub Docs. A short walk through repositories, branches, commits and pull requests on GitHub.
- [Language-Research-Technology](https://github.com/Language-Research-Technology), GitHub. The organisation that holds most of LDaCA's code, including Crate-O, the profile and the corpus-tools.
