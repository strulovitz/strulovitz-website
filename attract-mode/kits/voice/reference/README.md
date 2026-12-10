# THE VOICE REFERENCES

These are PUBLIC by Nir's decision D139 (2026-12-10). They live here in Git and
in the local folder `~/attract-mode-files/voice/reference/`.

- `hebrew.wav` + `hebrew.txt` -- the long Hebrew reference (1:45), used by VoxCPM2.
- `english.wav` + `english.txt` -- the long English reference (1:53), used by VoxCPM2.
- `hebrew-25s.wav` + `hebrew-25s.txt` -- the short Hebrew reference, used by Drama 3.
- `english-25s.wav` + `english-25s.txt` -- the short English reference, used by Drama 3.

VoxCPM2 needs only the sound; Drama 3 needs the sound and its exact text.
Drama 3 uses a SHORT reference because its codec encode graph cannot hold the
105 s reference on a 12 GB card. The short English text was transcribed from its
own clip with Whisper large-v3, so it matches that audio.

The standard FOUR versions (D143): Drama 3 English (best), VoxCPM2 English
(alternative), VoxCPM2 Hebrew (best), Drama 3 Hebrew (alternative). The visitor
chooses; all four are linked on the Level page.

The rest of AM-LAW 13 stands: Moodle's data, passwords, keys, customers and
session recordings never enter Git. Do not delete these files, and do not
rename them without updating `config/voice`.
