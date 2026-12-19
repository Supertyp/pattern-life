---
title: Using the LDaCA API from a notebook
type: technique
cluster: language-data
problem: Downloading collection files one at a time from the portal is slow and can't be repeated, but scripted access needs a key, respect for the licence terms and somewhere suitable to run.
appliesWhen:
  - you analyse LDaCA collections in Jupyter with Python
  - you need more files than you want to download by hand
  - you want others to be able to rerun your analysis
authors: [Pattern Life team]
published: 2026-12-20
related: [api-keys-out-of-notebooks, polite-api-harvesting, ldaca-access-control, pin-the-environment, data-provenance-notes]
---

## Summary

This pattern is for researchers and postdocs who want to work with collections from the Language Data Commons of Australia (LDaCA) in a Jupyter notebook. It describes how to authenticate, download only what you need with the `ldaca-py` library, and where to run the notebook now that LDaCA's own BinderHub has closed.

| Recommendation | Why? |
| --- | --- |
| Generate an API key under *User Information* in the portal, and load it from an environment variable or a prompt, never from a cell. | The key acts as you, with your access to restricted collections, so it's as sensitive as your password. |
| Install `ldaca-py` from GitHub and pin the exact version in your environment file. | It's installed straight from its repository, so without a pin your notebook may break when the code changes. |
| Fetch the collection's metadata first, then download only the files you need with a file picker. | You get a smaller, faster download and put less load on a shared service. |
| Keep downloads in a local data folder outside Git, and record the collection id, date and licence. | You don't download the same files twice, your results can be traced to their source, and licensed data isn't republished by accident. |
| Run the notebook on your own machine, the ARDC Nectar BinderHub or mybinder.org, and keep restricted data off public services. | The old LDaCA BinderHub has been decommissioned, and mybinder.org is a public service that isn't meant for restricted material. |

## Context

This pattern suits computational work on whole collections, such as counting features across every transcript in a corpus. In the postdoc journey it follows [Understanding LDaCA access control](../ldaca-access-control/), because the key only reaches what your licences allow.

It does not suit a quick look at a few items, which is easier in the portal, or code-free analysis, which LDaCA's Wordflow app handles.

There's a trade-off between local copies and fetching fresh. A local copy is fast and makes your analysis repeatable, but it can go stale and multiplies copies of restricted data. Keep one copy per project, note when you downloaded it, and delete restricted material when the project ends if the licence asks you to.

## Usage

**Getting a key:** log in to the [LDaCA portal](https://data.ldaca.edu.au/), open *User Information* under your name, and select *Generate* under API Key. Keep it in an environment variable or a `.env` file that Git ignores (see [Keeping API keys out of notebooks](../api-keys-out-of-notebooks/)). The LDaCA `notebook-hello-world` example uses Python's `getpass` to prompt for the key instead, which suits shared or Binder sessions. The REST API takes the key as a bearer token, so you can also call it from R or with plain `requests`.

**Downloading a collection:** install the library with `pip install ldaca@git+https://github.com/Language-Research-Technology/ldaca-py.git`, then pin the commit you used (see [Pinning the environment](../pin-the-environment/)). Copy the collection's id, which starts with `arcp://`, from the portal.

```python
import os
from ldaca.ldaca import LDaCA

ldaca = LDaCA(url="https://data.ldaca.edu.au/api",
              token=os.environ["LDACA_API_KEY"])
ldaca.retrieve_collection(
    collection="arcp://name,my-corpus/corpus/root",  # from the portal
    collection_type="Collection",
    data_dir="data")
```

After that, `store_data` downloads the files of the collection's objects. Pass it a `file_picker` function, for example one that keeps only CSV transcripts, so you don't pull every audio file. Don't run downloads in tight loops or many at once (see [Harvesting from APIs politely](../polite-api-harvesting/)).

**Recording where data came from:** write down the collection id, download date, licence and any filter you used, in the notebook's opening cell or a provenance file (see [Recording data provenance](../data-provenance-notes/)). To turn a downloaded crate's metadata into tables you can query, `rocrate-tabular` converts an RO-Crate into an SQLite database.

**Where to run it:** at the time of writing (December 2026), the old LDaCA BinderHub address shows only a decommissioning notice pointing to mybinder.org and the ARDC Nectar BinderHub. The Nectar service asks you to log in first. Make your repository launchable on either (see [Making a repository Binder-ready](../binder-ready-repository/)), and keep restricted collections for your own machine or an approved institutional environment.

## References

- [ldaca-py](https://github.com/Language-Research-Technology/ldaca-py), Language Research Technology (GitHub). The Python wrapper for the LDaCA REST API, with examples.
- [notebook-hello-world](https://github.com/Language-Research-Technology/notebook-hello-world), Language Research Technology (GitHub). A minimal notebook that makes one authenticated request.
- [LDaCA BinderHub decommission notice](https://github.com/Language-Research-Technology/ldaca-binderhub-notice), Language Research Technology (GitHub). Why the old BinderHub is gone and what to use instead.
- [ARDC BinderHub Service](https://ardc.edu.au/services/ardc-nectar-research-cloud/ardc-binderhub-service/), Australian Research Data Commons. The Nectar BinderHub for running notebooks.
- [rocrate-tabular](https://github.com/Language-Research-Technology/rocrate-tabular), Language Research Technology (GitHub). Turns an RO-Crate into tables and SQLite.
