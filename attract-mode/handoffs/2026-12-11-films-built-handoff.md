# ATTRACT MODE -- THE FOUR WALKTHROUGH FILMS ARE BUILT -- 2026-12-11 (night)

Machine: desktop-linux (Linux Mint 22, RTX 4070 Ti, 12 GB).

READ THIS AFTER AGENTS.md. It continues
`handoffs/2026-12-11-voice-four-versions-and-hebrew-edition-handoff.md`
(that one ends with "the four films do not exist yet"). They exist now.

--------------------------------------------------------------------------------
## 1. WHAT EXISTS NOW

FOUR Walkthrough films are produced, 1920x1080, 30 fps, with sound, captions
and chapters. By D149 only TWO are published and shown: Drama 3 English (best
English) and VoxCPM2 Hebrew (best Hebrew). The other two are produced and
archived; they are not uploaded and not linked.

| version | duration | file (big-files masters) |
|---|---|---|
| Drama 3, English (best) -- PUBLISHED | 537.8 s (8:58) | `~/attract-mode-files/masters/level-silent-hill-2-en-drama3/film/silent-hill-2-imo-1973-4-drama3-en.mp4` |
| VoxCPM2, English (alt) -- archived | 500.4 s (8:20) | `~/attract-mode-files/masters/level-silent-hill-2-en-voxcpm2/film/silent-hill-2-imo-1973-4-voxcpm2-en.mp4` |
| VoxCPM2, Hebrew (best) -- PUBLISHED | 444.1 s (7:24) | `~/attract-mode-files/masters/level-silent-hill-2-he-voxcpm2/film/silent-hill-2-imo-1973-4-voxcpm2-he.mp4` |
| Drama 3, Hebrew (alt) -- archived | 562.8 s (9:23) | `~/attract-mode-files/masters/level-silent-hill-2-he-drama3/film/silent-hill-2-imo-1973-4-drama3-he.mp4` |

The MP4s are NOT in Git (video). The film's DATA is in Git, beside each
version: `levels/silent-hill-2/film/<engine>/<edition>/`
  pages.json     the film the golden film plays (pages, shapes, seconds)
  captions.srt   one caption per spoken sentence
  upload.txt     title, description, chapters for YouTube
  heard.json     what the ear heard, with the second of every word

`levels/silent-hill-2/voice/VERSIONS.md` has the same table.

--------------------------------------------------------------------------------
## 2. THE ONE COMMAND

From `attract-mode/line/`:

    uv run am level film silent-hill-2 [en|he] [drama3|voxcpm2] [--draft] [--data-only] [--ear]

- `--data-only` builds pages.json + captions + upload.txt and prints the page plan.
- `--draft` renders 854x480, 15 fps, with sound (never uploaded).
- `--ear` runs the ear first (Whisper large-v3) and rebuilds with exact word
  times; it writes/uses `heard.json`. A re-run without `--ear` uses the saved
  `heard.json`.
- A final run renders 1920x1080, 30 fps, builds the soundtrack, muxes, and
  writes the MP4 to the big-files masters. The soundtrack WAV is scratch only
  and never enters the repo.

The film stage is `line/src/attract_line/film.py`. It reads the Guide pages
(the edition's own), the drawn pictures (`pictures/page-NN.json`) and one voice
manifest, and writes the data the golden film expects. It does not write Manim
code per Level.

--------------------------------------------------------------------------------
## 3. WHAT WAS BUILT OR FIXED TODAY (all in Git)

1. MANIM. Manim Community 0.22.1 added to the line's uv environment (the pin
   already asked for it). System packages `libpango1.0-dev` and `libcairo2-dev`
   were installed once, because `manimpango` builds against them.
2. THE FILM STAGE (`line/src/attract_line/film.py`, new). Builds the film data,
   the soundtrack (ffmpeg, every sentence at its second), the captions, the
   YouTube text, the draft and final renders, and the length checks.
3. THE EAR (`line/ear.py`, new) and `--ear`. Runs on the SYSTEM python3, which
   has openai-whisper 20250625 and the large-v3 model cached. The line's
   environment stays clean. It writes word times; the timeline then draws each
   line at the word, not evenly.
4. HEBREW IN THE TIMELINE. `kits/film/timeline.py` counted only `[a-z0-9]`, so
   Hebrew words were invisible to it. It is now Unicode-aware
   (`[^\W_]+`); the English example still prints the exact same seconds.
5. HEBREW IN MANIM. Manim's `Text` returns ZERO width for short single Hebrew
   words at normal sizes ("מנורה", "השאלה"); `MarkupText` renders them. The
   golden film now uses `MarkupText` for Hebrew only and `Text` for English,
   unchanged.
6. THE DRAWER'S FRAME. The frame is the SCENE's frame (all its points), now
   padded by the largest circle body used anywhere in that scene, so the reach
   circles are never cut off and every page of a scene keeps ONE frame (no
   jumping). A first attempt that framed only the drawn shapes was wrong: it
   zoomed pages differently and was reverted the same hour.
7. VOXCPM2 AND ALL-CAPS NAMES. VoxCPM2 speaks "MIRROR TWIN" as nonsense
   ("Bye!"); ordinary case is perfect. The voice now speaks English NAME-page
   titles in ordinary case for `voxcpm2` only; the Guide and the film still
   DISPLAY them in capitals. Four English VoxCPM2 title clips were re-spoken.
8. DRAMA 3 HEBREW AND THE COLON. Drama 3's Hebrew front end drops the words
   before a colon ("נקטין את זה: ..." came out as "מנורה אחת ..."; a fresh take
   did the same). The adapter now sends a comma instead of a colon for
   Drama3+Hebrew (Part 06, 6.6, engine say-as). The Guide keeps the colon. Nine
   Hebrew Drama3 sentences were re-spoken; both `head` checks now include the
   intro. The four full listening WAVs for the two changed versions were
   rebuilt, and the changed sentence WAVs were copied into Git.
9. THE VISUAL PASS (same night, after Nir asked why so little of the voice was
   shown, and then corrected the first attempt: NOT subtitles under the
   picture, but the number BESIDE the line or point it measures, like a maths
   textbook). Every number the voice says is now written on the diagram at
   its own place, from ANCHORS in numbers.py (segments, points, circles,
   scene places), appearing with its sentence and giving way to the next
   sentence's numbers so nothing piles up. Long values are shown to two
   decimals (6.93, 10.58). The drawer writes the scene->stage frame into the
   picture JSON so a label can sit exactly on the geometry. Placement avoids
   dots and point names automatically. Mirror lines are strong, circles are
   light grey, the base is strong, and on the JOB page a small orange light
   dot travels lamp -> street -> eye while the voice describes it. The frames
   were checked with vision before this was accepted. No voice was re-spoken
   and no Guide text changed.
10. THE EAR'S SHARE (config/voice). The rule is "nine words in ten". English is
   measured on words at 0.9. Hebrew is measured on characters at 0.84:
   unvocalised Hebrew is merged and split by the ear (כאשר / כשהדרך,
   קו הראי / כה הרי) while the narration is the same. The two REAL truncations
   the ear caught (above) are fixed; everything else the ear flags is its own
   Hebrew mishearing. The limits are in `config/voice` with the reason.

--------------------------------------------------------------------------------
## 4. THE EAR RESULT

All four versions pass. Real defects found and fixed: the two Drama3 Hebrew
truncations and the VoxCPM2 English name titles. No wrong sentence survived.

Length checks: all four under the 12-minute limit (7:24 to 9:23).

--------------------------------------------------------------------------------
## 5. WHAT IS NEXT (in this order)

1. NIR WATCHES THE FOUR FILMS. They are the real deliverable; listen with
   headphones, in both languages, and judge the voice and the timing. Madie
   checks the Hebrew (D138).
2. UPLOAD THE TWO PUBLISHED FILMS TO YOUTUBE (D149: Drama 3 English and
   VoxCPM2 Hebrew; the other two stay archived). Each folder's `upload.txt` has the title, the
   description and the chapters. Nir uploads; paste the four addresses back.
   Answers: public, not made for kids, AI use NO (Part 06, 6.13: cloning one's
   own voice and gameplay need no disclosure), embedding allowed.
3. THE TWO MOODLE LINKS (D149; D143 said four) -- BUILT AND LIVE on
   2026-12-11: "Walkthrough -- Drama 3, English (best)" and
   "Walkthrough -- VoxCPM2, Hebrew (best)" are two URL activities in the Free
   Play Level section (builder: line/moodle/build-walkthrough-links.php).
   - Level card: add `walkthrough-video-drama3-en`, `walkthrough-video-voxcpm2-en`,
     `walkthrough-video-voxcpm2-he`, `walkthrough-video-drama3-he`; the old
     single property stays, read as the four.
   - The vault allowed-properties/schema must learn the four.
   - The Level page shows TWO labelled links side by side, in the free section:
     "Walkthrough -- Drama 3, English (best)" and
     "Walkthrough -- VoxCPM2, Hebrew (best)". The two alternatives are archived
     and never linked.
4. THE PACKAGES. DONE 2026-12-11: the HEBREW edition is LIVE in Moodle --
   Hebrew Guide (SCORM) in Free Play, Hebrew toy and Hebrew Challenge (SCORM)
   in Insert Coin, beside the English; and both Guides are also published as
   plain pages under /am/guide/ with "open to guests" links in Free Play, so
   the free Guide needs no login in either language. Builders:
   line/moodle/build-hebrew-edition.php and build-free-guide-links.php.
   The ENGLISH SCORM packages in Moodle were refreshed on 2026-12-11 with the
   current builds (the quiz `{...}` slips are gone; the corrected pictures
   are in), using Moodle's own update (same ids, scores kept).
   The dual-language layout is LIVE (D150): one Level section per course, a
   bilingual introduction and broadcast, then an English block and a Hebrew
   block, every link with a description in its own language, the Hebrew ones
   translated from the English; course and section summaries carry both
   languages. Builders: update-english-packages.php and
   build-dual-language-layout.php.
5. THEN: the rest of the roadmap (more Levels, the Moodle layout, the film line
   for the next Level, the audits).

--------------------------------------------------------------------------------
## 6. FACTS THAT COST TIME TODAY -- DO NOT REDISCOVER

- Manim is in the LINE's environment (`uv run manim`), not the system.
- The ear MUST run on `/usr/bin/python3` (whisper + large-v3 cached); the
  line's venv has no whisper. `film.py` does this by itself.
- Manim's `Text` drops short single Hebrew words at normal sizes. Use
  `MarkupText` for Hebrew (the golden film does).
- VoxCPM2: an ALL-CAPS name is gibberish. Sentence case is perfect.
- Drama 3 Hebrew: a colon before a clause makes it drop that clause. A comma
  is spoken in full. This is in the adapter now.
- The film render must use a fresh media folder per run and the exact
  quality folder (`1080p30` vs `480p15`); an old draft in the same folder was
  picked up once and muxed as a "final".
- The soundtrack WAV belongs in scratch or the big-files masters, NEVER in
  the repo workshop.
- One heavy GPU thing at a time (D68). Drama3 loads its server for about
  seven to ten minutes on the first sentence; it is fast after.

--------------------------------------------------------------------------------
## 7. EXACT COMMANDS

    cd attract-mode/line
    uv run am level film silent-hill-2 en drama3 --data-only
    uv run am level film silent-hill-2 en drama3 --ear --data-only
    uv run am level film silent-hill-2 en drama3            # final 1080p
    uv run am level film silent-hill-2 en drama3 --draft    # 480p, never upload
    uv run am level pack silent-hill-2 en
    uv run am level pack silent-hill-2 he
    uv run am level check silent-hill-2

Ear alone (system python, if needed):

    /usr/bin/python3 attract-mode/line/ear.py silent-hill-2 he drama3 /tmp/heard.json

--------------------------------------------------------------------------------
## 8. GOOD NIGHT

The four films exist, with sound, captions, chapters and a passed ear check.
The next session starts with Nir watching them, then YouTube, then the four
Moodle links (D143). Do not touch Moodle, Caddy or the tunnel unless Nir says.

2026-12-11, Israel.
