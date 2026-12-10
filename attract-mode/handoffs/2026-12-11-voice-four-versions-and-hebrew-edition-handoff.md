# ATTRACT MODE -- END-OF-DAY HANDOFF -- 2026-12-11

The long session that began on 2026-12-10 and ended on the night of 2026-12-11
(Israel). Machine: desktop-linux (Linux Mint 22, RTX 4070 Ti, 12 GB).

READ THIS FILE FIRST NEXT TIME, after AGENTS.md. The 2026-12-03 pointer in
AGENTS.md is older; this file supersedes it for the voice / Hebrew edition /
four-versions work. Then read STATE.md, DECISIONS.md and the Bible additions
D139-D143.

--------------------------------------------------------------------------------
## 1. SHORT SITUATION

The golden Level (Silent Hill 2, IMO 1973/4) now has:

1. A Hebrew edition of the Guide, Challenge, toy and Level page, built and
   packaged (text, RTL, Hebrew player words, package ids ending -he).
2. FOUR complete narrations of its Walkthrough text -- two languages x two
   engines -- with the visitor's choice fixed as a Bible rule (D143):
   - Drama 3, English -- the BEST English.
   - VoxCPM2, English -- the alternative English.
   - VoxCPM2, Hebrew -- the BEST Hebrew.
   - Drama 3, Hebrew -- the alternative Hebrew.
3. The four audio sets and manifests in Git, plus four combined full WAVs for
   listening and one short proof.
4. The full voice step in the line: `am level voice NAME [en|he]
   [voxcpm2|drama3] [--page N] [--list]`.

The four **Walkthrough films do NOT exist yet**, so the four Moodle links are not
on the live Level page yet. A link needs a film. That is the next big step
(section 8).

The live Moodle site was NOT changed today. Do not touch Moodle, Caddy or the
tunnel unless Nir says.

--------------------------------------------------------------------------------
## 2. THE TRUTH FILES

- `AGENTS.md` -- local only, never Git. Its top pointer points here. The memory.
- `attract-mode/handoffs/2026-12-11-voice-four-versions-and-hebrew-edition-handoff.md`
  -- THIS FILE. The detailed day and next steps.
- `attract-mode/STATE.md` -- the one page state; top has D137-D143.
- `attract-mode/DECISIONS.md` -- D139, D140, D141, D142, D143 are today's record.
- `attract-mode/bible/`:
  - part-00.md -- D143 vision addition (four versions, visitor chooses).
  - part-02.md -- D143: the Level card gets four walkthrough-video properties.
  - part-06.md -- D143: four narrations, not two (supersedes "produced TWICE").
  - part-08.md -- D143: four labelled Moodle links, no default, no hidden.
  - plus D139 corrections to AM-LAW 13/Part 01/Part 06 (voice references public),
    D140 (mirror ראי), D141 (twin feminine / key), D142 (no niqqud in voice).
- `attract-mode/config/voice` -- refs per engine/language, no niqqud, four
  versions, Drama 3 short refs.
- `attract-mode/config/hebrew` -- Hebrew wording rules; voice references public.
- `attract-mode/kits/voice/adapter.py` -- the one door; engine + language.
- `attract-mode/levels/silent-hill-2/voice/VERSIONS.md` -- the four current
  versions with durations; read it next to this file.
- `attract-mode/levels/silent-hill-2/voice/<engine>/<edition>/voice.json` --
  the four 86-sentence manifests.
- `attract-mode/levels/silent-hill-2/voice/audio/` -- the four WAV sets, the
  four full WAVs, the proof (pushed to Git today; see section 6).

--------------------------------------------------------------------------------
## 3. WHAT WE DID TODAY, IN ORDER (with commits)

The session first built the voice adapter, then the references, then the Hebrew
edition, then found and fixed a chain of real voice/TTS problems, then fixed the
four-version policy in the Bible.

1. VOICE ADAPTER -- commit 0425f47.
   - `attract-mode/kits/voice/adapter.py`: one sentence in, one WAV out; engine
     is a parameter (`voxcpm2` or `drama3`); sentence fingerprint cache; batch
     mode; say-as list; private/public reference rules; GPU guard.
   - `attract-mode/config/voice`, `kits/voice/README.md`.
   - Selftest 15 checks.
2. ENGINE ERRORS AND DRAMA 3 -- commit 96d4e96.
   - The adapter now shows the engine's own HTTP error, not a bare code.
   - Drama 3 refuses a voice reference without its exact transcript; the adapter
     asks for `reference_text` before loading the 25 GB model.
   - Both engines verified on Nir's own voice.
3. THE HEBREW TEST SAMPLE'S TEXT -- commit 0940882.
   - Whisper large-v3 recovered the text of the 25 s Hebrew test sample; saved
     as `kits/voice/sample-text-he-test-2026-12-10.md` (audio private then).
4. D139 -- THE VOICE REFERENCES BECOME PUBLIC -- commit 7b27edd.
   - Nir overruled the old "voice sample is private" rule. Reference recordings
     and their texts are public in Git, in `kits/voice/reference/` and
     `~/attract-mode-files/voice/reference/`.
   - The rest of AM-LAW 13 stands (Moodle data, passwords, keys, customers never
     Git/chat).
   - Hebrew 1:45 reference recorded with Audacity (big partition); text saved.
5. THE ENGLISH REFERENCE -- commit fd228b3.
   - English 1:53 reference recorded; text; adapter `--language he|en`; config
     per language.
6. THE EDITION-AWARE PACKER -- commit cdf6279.
   - `am level pack NAME en|he`; English package rebuilt byte-identical; Hebrew
     edition is a drop-in in `levels/silent-hill-2/editions/he/` (guide.md,
     challenge.md, toy.html, preview.html); numbers and pictures shared; package
     ids `-he`; English ids unchanged so live scores survive.
7. THE HEBREW EDITION + TWO REAL FIXES -- commit c4b2a5c.
   - DeepSeek translated the golden Level itself: all 28 Guide pages, all 10
     Challenge questions, the toy words and the Level page. RTL, Hebrew player
     words, Hebrew manifest titles, `-he` package ids.
   - The English quiz had two wrong-answer slips that showed literal `{...}`
     (`{stamp-square}`, `{boss-r-square}`); now filled everywhere.
   - READMEs and STATE updated.
8. THE TOY 404 -- commit caf8721.
   - The Level preview's toy button pointed at `toy/index.html`; the toy file is
     `toy.html`. Both editions fixed to `toy/toy.html`.
9. THE VOICE STEP -- commit edae287.
   - `am level voice NAME [en|he] [voxcpm2|drama3] [--page N] [--list]`.
   - Speaks the Guide's film pages (28 pages minus TRY/ANSWER/CREDITS = 86
     sentences), fills braces with numbers, strips emojis (never spoken), calls
     the adapter batch, writes per-page/per-sentence WAVs + `voice.json`.
   - Page 1 proofs were made in both languages.
10. HEBREW MIRROR WORD -- commit f9e1478, D140.
    - מראה was read by the TTS as "sight" and mispronounced. Nir chose ראי
      (masculine). Every Level Hebrew occurrence changed; grammar fixed
      (הראי יודע, הראי הוא, הראי הנסתר, תאומת הראי, קו הראי).
11. HEBREW NUMBERS -- commit aac46bb.
    - The Hebrew TTS read digits with English rules. Every number in the Hebrew
      narration is now a Hebrew word (3 -> שלושה, 11.544 -> אחת עשרה נקודה חמש
      ארבע ארבע, 25 -> עשרים וחמישה). The Guide display still shows digits.
12. FEMININE TWIN + KEY -- commits ff77c65 and d00f111, D141/D142.
    - The twin of a point/lamp is feminine: תאומה / תאומת / התאומות, with
      feminine verbs. Never masculine תאום (the TTS reads it "coordination").
    - First attempt used pointed say-as (niqqud). That made those sentences
      FAINT and FAST (-20 to -38 dB, against normal -13 to -15 dB). Nir heard it.
      D142 removed ALL niqqud from the voice. The twin stays unpointed and normal.
    - מפתח (key) was read "developer" (mefateakh); pointed forms broke the audio
      too. The neutral retelling now uses a lost coin (מטבע). The official Boss
      problem (mines) is unchanged. This is a deliberate wording choice; see
      section 7.
13. DRAMA 3 FULL VERSIONS + SHORT REFERENCES -- commit 22ea44b.
    - Drama 3's codec could not encode the 105 s reference on the 12 GB card
      ("failed to allocate Fish DAC codec encode graph"); all 86 failed.
    - Fix: VoxCPM2 keeps the long references; Drama 3 uses 25 s references
      (hebrew-25s.wav + text; english-25s.wav cut from the long one + Whisper
      transcript). Both stored in Git and local.
    - Adapter now selects `<engine>_reference_<language>` first; Drama 3 per-
      sentence failures no longer throw away the rest.
    - Engine-specific storage:
      audio: `~/attract-mode-files/masters/level-silent-hill-2-<edition>-<engine>/voice`
      manifests: `levels/silent-hill-2/voice/<engine>/<edition>/voice.json`.
    - Both dramas succeeded: English 487.5 s, Hebrew 508.9 s.
14. D143 -- THE FOUR VERSIONS ARE LAW -- commit 2cd6161.
    - Bible ADDITION blocks in Parts 00, 02, 06, 08; DECISIONS D143; config/voice;
      STATE; `voice/VERSIONS.md`.
    - The four labels and best/alternative order; the visitor chooses; no hidden
      version, no default.

--------------------------------------------------------------------------------
## 4. THE FOUR NARRATIONS -- EXACT PATHS AND DURATIONS

Each has 86 files, one per spoken sentence, named `page-XX-sYY.wav`.

DRAMA 3, ENGLISH -- best English -- 487.5 s
  audio:  ~/attract-mode-files/masters/level-silent-hill-2-en-drama3/voice
  manifest: attract-mode/levels/silent-hill-2/voice/drama3/en/voice.json
  full:   attract-mode/levels/silent-hill-2/voice/audio/full/walkthrough-narration-en-drama3.wav

VOXCPM2, ENGLISH -- alternative English -- 451.7 s
  audio:  ~/attract-mode-files/masters/level-silent-hill-2-en-voxcpm2/voice
  manifest: attract-mode/levels/silent-hill-2/voice/voxcpm2/en/voice.json
  full:   attract-mode/levels/silent-hill-2/voice/audio/full/walkthrough-narration-en-voxcpm2.wav

VOXCPM2, HEBREW -- best Hebrew -- 393.9 s
  audio:  ~/attract-mode-files/masters/level-silent-hill-2-he-voxcpm2/voice
  manifest: attract-mode/levels/silent-hill-2/voice/voxcpm2/he/voice.json
  full:   attract-mode/levels/silent-hill-2/voice/audio/full/walkthrough-narration-he-voxcpm2.wav

DRAMA 3, HEBREW -- alternative Hebrew -- 508.9 s
  audio:  ~/attract-mode-files/masters/level-silent-hill-2-he-drama3/voice
  manifest: attract-mode/levels/silent-hill-2/voice/drama3/he/voice.json
  full:   attract-mode/levels/silent-hill-2/voice/audio/full/walkthrough-narration-he-drama3.wav

Short proof of the twin/coin sentences: `voice/audio/proof/walkthrough-twin-coin-proof-he.wav`.

The audio is ALSO in Git under `voice/audio/{voxcpm2,drama3}/{en,he}/` (all 344
sentence WAVs), and the four full WAVs under `voice/audio/full/`. The manifests'
`audio_dir` points to the big-files masters; on a fresh clone, copy the repo
audio into `~/attract-mode-files/masters/...` (or point the film at the repo
copies).

DO NOT USE: `walkthrough-twin-key-proof-he.wav` (the faint/pointed old proof).
It is obsolete. Use `walkthrough-twin-coin-proof-he.wav`.

--------------------------------------------------------------------------------
## 5. CURRENT STATE OF THE GOLDEN LEVEL

- English text edition: `levels/silent-hill-2/` (source).
- Hebrew text edition: `levels/silent-hill-2/editions/he/`.
- Packages: `packages/level-silent-hill-2/` (English) and
  `packages/level-silent-hill-2-he/` (Hebrew). The English quiz fix is in the
  Git packages; the LIVE Moodle English quiz still has the old `{...}` slips and
  must be re-uploaded. The Hebrew packages have never been uploaded.
- The English and Hebrew **films (Walkthroughs) are NOT built**. Only the four
  narration audio sets exist.
- The four Moodle links therefore do not exist yet. D143 requires them when the
  four films exist.
- The Level card still has the old single `walkthrough-video` property; D143
  adds four properties (`walkthrough-video-drama3-en`, `...-voxcpm2-en`,
  `...-voxcpm2-he`, `...-drama3-he`). The vault schema/allowed-properties code
  has not been changed for them yet.
- The live Moodle page (Free Play) still has the game broadcast and the Guide.
  Do not touch it unless Nir says.

--------------------------------------------------------------------------------
## 6. WHAT IS IN GIT NOW

All committed and pushed. The last code/docs commit before this handoff:
2cd6161. This handoff and the audio copies are committed together with it.

Key commits today:
0425f47 adapter; 96d4e96 engine errors/Drama 3 text; 0940882 sample text;
7b27edd D139 refs public; fd228b3 English ref/languages; cdf6279 edition packer;
c4b2a5c Hebrew edition + English quiz fix; caf8721 toy link; edae287 voice step;
f9e1478 mirror ראי D140; aac46bb Hebrew numbers; ff77c65 feminine twin (pointed,
superseded); d00f111 remove pointed say-as / coin D142; 22ea44b Drama 3 full
versions/short refs; 2cd6161 D143 four versions.

The 344 sentence WAVs, the four full WAVs, the proof, the short references and
the four manifests are all in Git after this handoff. The big-files copies stay
on the desktop for working.

--------------------------------------------------------------------------------
## 7. THE VOICE RULES THAT COST BLOOD -- DO NOT RE-LEARN

1. NO NIQQUd (pointed Hebrew) in the voice text. Pointed say-as made sentences
   faint and fast (-20 to -38 dB). D142. The written Guide may be unpointed
   normally.
2. The TTS is ambiguous with these written words:
   - מראה (mirror / sight) -> use ראי, masculine (D140).
   - תאום (twin / coordination) -> use the feminine תאומה / תאומת / התאומות,
     because the twin of a point/lamp is feminine (D141).
   - מפתח (key / developer) -> the TTS insists on "developer". The neutral Boss
     retelling uses מטבע (a lost coin), which a metal detector finds naturally.
     The official Boss problem is still mines. If Nir ever insists on the key
     word, we need a new pronunciation trick, not niqqud.
3. Numbers: the Hebrew narration turns every digit into Hebrew words (masculine
   for counts, feminine for decimals). The Guide display keeps digits.
4. The old reference recordings still say the old words (מראה, התאום, etc.).
   Their transcripts match their audio; they are clone samples, not Level text.
   Do not edit those transcripts without re-recording.
5. VoxCPM2 long batches grow CUDA memory and OOM. The adapter speaks in 8-sentence
   chunks and caches each chunk. The cache survives a failed chunk.
6. Drama 3 on the 12 GB card cannot encode a 105 s reference. Use the 25 s
   references. The first sentence loads the model (minutes); after that fast.
   The adapter catches per-sentence Drama 3 failures now.
7. One engine at a time on the GPU (D68). The adapter checks before starting.

--------------------------------------------------------------------------------
## 8. WHAT NEEDS TO BE DONE NEXT (IN THIS ORDER)

1. THE FOUR WALKTHROUGH FILMS (the next big build).
   - Use `levels/silent-hill-2/guide.md` (English) and
     `levels/silent-hill-2/editions/he/guide.md` (Hebrew), their PICTURE blocks,
     the picture lists and the four narration sets (section 4).
   - The film kit exists: `kits/film/film.py` and `kits/film/timeline.py`
     (Part 06). It is not yet wired to this Level.
   - Make four films: Drama3 English (best), VoxCPM2 English (alternative),
     VoxCPM2 Hebrew (best), Drama3 Hebrew (alternative). Same Guide, four sound
     tracks; same pictures.
   - Run the EAR CHECK and the LENGTH CHECK (Part 06, 6.6). The speech-to-text
     engine is openai-whisper 20250625 with large-v3 cached (we used it for the
     25 s English transcript). Pin it in `config/pins` when used.
   - The four films go to YouTube; their four addresses go on the Level card.
2. THE FOUR MOODLE LINKS (D143).
   - Add four walkthrough-video properties to the Level card and the
     allowed-properties/schema; the old single property stays but is read as the
     four.
   - The Level page shows four labelled links side by side:
     "Walkthrough -- Drama 3, English (best)",
     "Walkthrough -- VoxCPM2, English (alternative)",
     "Walkthrough -- VoxCPM2, Hebrew (best)",
     "Walkthrough -- Drama 3, Hebrew (alternative)".
   - No default, no hidden version. All four in the free section (Part 08, 8.4).
   - The Moodle two-edition layout (D138) and the four links are one design; write
     it down before building it (Part 08).
3. RE-UPLOAD THE PACKAGES.
   - English quiz: the two literal `{...}` slips are fixed in Git; the live
     Moodle quiz is stale. Re-upload when Nir agrees.
   - Hebrew Guide/toy/Challenge packages: never uploaded; the Moodle Hebrew
     edition awaits.
4. NIR/MADIE CHECK THE HEBREW.
   - The four Hebrew files and the four narrations. The best/alternative labels
     are Nir's judgement; they may change with a future engine mix.
5. THEN THE REST OF THE ROADMAP.
   - More Levels with the four versions; the Moodle layout; the film line; the
     ear; the audits; the four versions are now the standard.

--------------------------------------------------------------------------------
## 9. EXACT COMMANDS FOR NEXT TIME

From `attract-mode/line/`:

    uv run am level voice silent-hill-2 en voxcpm2
    uv run am level voice silent-hill-2 he voxcpm2
    uv run am level voice silent-hill-2 en drama3
    uv run am level voice silent-hill-2 he drama3
    uv run am level voice silent-hill-2 he --page 1 --list
    uv run am level pack silent-hill-2 en
    uv run am level pack silent-hill-2 he
    uv run am level check silent-hill-2
    uv run am level open silent-hill-2 he

Adapter checks:

    cd attract-mode/kits/voice
    python3 adapter.py selftest
    python3 adapter.py engines

The adapter's short/long references are in `config/voice`; the say-as list is
empty on purpose (D142).

--------------------------------------------------------------------------------
## 10. BOOT SEQUENCE FOR THE NEXT AGENT

1. Read AGENTS.md top pointer -> this file.
2. `git -C /home/nir/strulovitz-website pull`.
3. Read: this file, STATE.md, DECISIONS.md (D139-D143), Bible Parts 00/02/06/08
   additions, `config/voice`, `config/hebrew`, `voice/VERSIONS.md`.
4. Check the four audio sets and manifests; check the masters paths.
5. Greet Nir briefly with emojis; tell him the four narrations are ready and the
   next step is the four Walkthrough films + the four Moodle links.
6. Do not touch the live Moodle/Caddy/tunnel unless Nir says.
7. Do only what Nir says; short messages; important thing last; emojis.

--------------------------------------------------------------------------------
## 11. THE DECISIONS OF TODAY

- D139 -- voice reference recordings and texts are public in Git; the rest of
  AM-LAW 13 stands.
- D140 -- the Hebrew mirror word is ראי (masculine), never מראה.
- D141 -- the twin of a point is feminine (תאומה/תאומת/התאומות); מפתח is a key
  (mafteakh), never "developer".
- D142 -- no pointed Hebrew (niqqud) in the voice; pointed say-as made sentences
  faint and fast. The twin stays unpointed; the key becomes a coin in the
  neutral retelling.
- D143 -- FOUR voice versions for every voiced thing; visitor chooses:
  Drama 3 English (best), VoxCPM2 English (alternative), VoxCPM2 Hebrew (best),
  Drama 3 Hebrew (alternative). The four Moodle links; no default; no hidden.

--------------------------------------------------------------------------------
## 12. GOOD NIGHT

The four narrations are done and in Git; the Hebrew edition is done; the four
version rule is law. The next session starts with the four Walkthrough films and
then the four Moodle links.

Good night from Israel. 2026-12-11.
