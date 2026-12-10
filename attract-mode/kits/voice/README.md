# THE VOICE ADAPTER

Part 06, section 6.6. Nir's decision D137: both voice engines stay, and one
sentence may be spoken by either. This folder holds the ONE door between the
line and a voice engine.

    kits/voice/adapter.py     the code (plain Python, no other libraries)
    ../../config/voice        the settings and the say-as list

The adapter is used by `am level voice`; the `am voice` word is not wired to it yet.
D143: every voiced thing is produced in FOUR versions -- Drama 3 English (best),
VoxCPM2 English (alternative), VoxCPM2 Hebrew (best), Drama 3 Hebrew
(alternative) -- and all four are linked on the Level page, the visitor choosing.

## BEFORE THE FIRST SOUND: THE REFERENCE

The references live at the paths in `config/voice`. `--language he|en` chooses
the pair (default `he`). Each engine has its own:

    VoxCPM2:  hebrew.wav, english.wav          (the long one-minute readings)
    Drama 3:  hebrew-25s.wav, english-25s.wav  (short; its 12 GB codec OOMs on 105 s)

They are PUBLIC by Nir's decision D139 (2026-12-10): the recordings and their
texts are also committed under `kits/voice/reference/`. The rest of AM-LAW 13
stands; only the voice reference files are public.

## THE COMMANDS

Speak one sentence:

    python3 attract-mode/kits/voice/adapter.py speak \
        --engine voxcpm2 \
        --language he \
        --text "THE SENTENCE" \
        --out /tmp/one.wav

Speak a whole file, one sentence per line, once per sentence:

    python3 attract-mode/kits/voice/adapter.py batch \
        --engine drama3 \
        --language en \
        --input /tmp/sentences.txt \
        --out-dir /tmp/sounds

See what is installed:

    python3 attract-mode/kits/voice/adapter.py engines

Checks that need no engine and no sound:

    python3 attract-mode/kits/voice/adapter.py selftest

## WHAT IT PROMISES

1. A sentence is spoken ONCE. The sound file is named after the sentence's
   fingerprint, in `cache`. Change one sentence and only that one is spoken
   again. `--no-cache` forces a fresh take.
2. The engine is a parameter: `voxcpm2` or `drama3`. Nothing outside this
   folder needs to know which one spoke.
3. VoxCPM2 runs by its own command-line tool and loads its model once per
   batch. Drama 3 is its own local server; the first sentence loads its model
   (about ten minutes), then a batch is fast. The adapter starts the server,
   reuses one that is already running, and stops only the one it started.
   Drama 3 also needs the reference recording's EXACT words: set
   `drama3_reference_text` in `config/voice`, or pass `--reference-text`.
   Without them it refuses, before loading its model.
4. One big AI app at the graphics card at a time (D68). If more than 3000 MB
   are already used, the adapter refuses and says so.
5. A sentence is never printed into a file name; the sound files are
   fingerprints, and the text lives in a small `.json` beside each one.
