---
title: Keeping archival audio masters
type: technique
cluster: language-data
problem: Audio gets converted, trimmed and compressed along the way, and if the only surviving copy is a low-quality MP3, the recording is permanently poorer for everyone who uses it later.
appliesWhen:
  - you have field recordings that should last for decades
  - you're preparing a deposit for a language archive
  - you need smaller copies for transcription, sharing or the web
authors: [Pattern Life team]
published: 2026-12-20
related: [language-collection-inventory, elan-file-hygiene, choose-a-language-archive, raw-data-read-only]
---

## Summary

This pattern is for researchers who record or digitise speech and want it preserved. It describes how to keep one uncompressed master file per recording and make every other version from it.

| Recommendation | Why? |
| --- | --- |
| Keep an uncompressed PCM WAV as the master, at the resolution it was recorded or digitised, and don't edit it. | WAV loses nothing and every language archive accepts it. Cleaning, trimming and normalising belong in derived copies. |
| Never upsample a recording to meet a standard, and never make an MP3 your master. | Upsampling adds bytes but no detail. MP3 discards sound for good, so if an MP3 is all you have, deposit it as it is and say so. |
| Make MP3 and other access copies from the master, and name them so they're clearly derived. | Small copies are what people listen to and transcribe with, but they can always be remade from the master. |
| For new recordings and tape digitisation, follow your archive's specification, such as PARADISEC's 24-bit, 96 kHz WAV. | You get a file the archive can take without conversion, with headroom for quiet speakers and later analysis. |
| Record the equipment, settings and a checksum for every master. | Future users can judge the quality, and the checksum shows whether the file has changed since. |

## Context

This pattern suits spoken and sung language recordings, whether born digital on a field recorder or digitised from cassette and reel-to-reel tape.

It does not suit video. Archives handle it differently: PARADISEC, for example, keeps MKV as the master and MP4 as the access copy. Check your archive's video formats before converting anything.

There's a trade-off between quality and storage. A mono hour at 24-bit, 96 kHz is about 1 GB, twice the size of the same hour at 48 kHz. The Language Archive accepts 16 or 24-bit at 44.1 or 48 kHz, while PARADISEC asks for WAV as close to 24-bit, 96 kHz as possible. Choose for the archive you'll deposit in (see [Choosing a language archive](../choose-a-language-archive/)) and buy enough storage, rather than recording at a lower setting to save space.

## Usage

**Recording:** set the recorder to WAV (sometimes labelled PCM or BWF), not MP3, before you leave for the field, and check it again after every firmware update or battery change. Write the recorder, microphone, sample rate and bit depth in your inventory (see [Taking stock of a language collection](../language-collection-inventory/)). Keep each session as one long file instead of hundreds of short clips: PARADISEC asks for small files to be joined before deposit.

**Keeping masters safe:** put masters in a read-only folder with their checksums (see [Keeping raw data read-only](../raw-data-read-only/)), and keep at least one copy on a different device or in institutional storage. Don't run noise reduction or volume normalisation on the master. If a cleaned version helps transcription, save it as a separate derived file.

**Making access copies:** generate them with a script so every copy is made the same way. For example, `ffmpeg -i EG1-FRED-20150108.wav -codec:a libmp3lame -q:a 2 EG1-FRED-20150108.mp3` makes a good-quality MP3. Speech recognition tools often want something different again: the Easper workflow, for instance, makes 16 kHz mono WAV copies for Whisper. In the collection's metadata the master is primary material and these copies are derived material.

**Linking transcriptions:** point each ELAN file at the master WAV, not at an access copy, so the pair stays together in the archive (see [Tidying ELAN files](../elan-file-hygiene/)).

## References

- [File formats](https://www.paradisec.org.au/deposit/file-formats/), PARADISEC. Asks for WAV as close as possible to 24-bit, 96 kHz, small files joined, and MKV and MP4 for video.
- [Accepted file formats](https://archive.mpi.nl/tla/accepted-file-formats), The Language Archive (MPI). Lists uncompressed PCM WAV at 16 or 24-bit and 44.1 or 48 kHz as a preservation format.
- [Guidelines on the Production and Preservation of Digital Audio Objects (IASA-TC 04)](https://www.iasa-web.org/Guidelines-on-the-Production-and-Preservation-of-Digital-Audio-Objects), International Association of Sound and Audiovisual Archives. The reference guide for audio archivists on digitisation, formats and metadata.
- [Easper](https://github.com/Aso-UniMelb/Easper), GitHub. A speech recognition workflow for field linguists that converts audio to 16 kHz mono WAV for Whisper, or to MP3 for sharing, and writes ELAN files.
