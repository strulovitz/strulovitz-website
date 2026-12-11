# ATTRACT MODE -- END OF 2026-12-11 -- DUAL LANGUAGE IS LIVE

Machine: desktop-linux (Linux Mint 22, RTX 4070 Ti). The site is served from
this PC (verified: `Served by mint-desktop`).

READ THIS AFTER AGENTS.md. It closes the day that built the four films and
then made the Level dual language on the live site.

--------------------------------------------------------------------------------
## 1. WHAT IS LIVE NOW

FREE PLAY -- https://www.strulovitz.org/course/view.php?id=2
- Bilingual introduction and the full beginning broadcast (English audio).
- ENGLISH block: the Guide (SCORM), the Guide open to guests, the Walkthrough
  (Drama 3, English, best).
- HEBREW block: המדריך (SCORM), מדריך פתוח לאורחים, הצפייה (VoxCPM2, Hebrew,
  best).
- Every link carries a short description in ITS OWN language; the Hebrew ones
  are translations of the English ones (D150).
- The two Guides also open with NO login:
  https://www.strulovitz.org/am/guide/silent-hill-2/index.html
  https://www.strulovitz.org/am/guide/silent-hill-2-he/index.html

INSERT COIN -- https://www.strulovitz.org/course/view.php?id=3
- ENGLISH block: the Toy and the Challenge.
- HEBREW block: הצעצוע והאתגר.
- Each with a description in its own language. Paid, so a guest is sent to
  the login and payment page -- that is correct.

THE TWO PUBLISHED WALKTHROUGHS (D149: produce four, publish two)
- Drama 3, English: https://www.youtube.com/watch?v=9sQV3RXsyrw
- VoxCPM2, Hebrew:  https://www.youtube.com/watch?v=HEmTzQrg2b4
The VoxCPM2 English and Drama 3 Hebrew films are produced and archived in
`~/attract-mode-files/walkthrough-films/alternatives (produced, not published)/`
and are NOT uploaded or linked.

--------------------------------------------------------------------------------
## 2. WHAT WAS CORRECTED TODAY

1. The ENGLISH SCORM packages in Moodle were refreshed with the current builds
   (`line/moodle/update-english-packages.php`): the quiz `{...}` slips are
   gone, the corrected pictures are in, same SCORM ids so scores stay.
2. The HEBREW edition was added to Moodle (`line/moodle/build-hebrew-edition.php`):
   Hebrew Guide in Free Play; Hebrew toy and Challenge in Insert Coin.
3. The free Guides were published as plain pages under `public/guide/` and
   linked "open to guests" (`line/moodle/build-free-guide-links.php`), because
   Moodle's SCORM asks a guest to log in (English and Hebrew alike).
4. The DUAL-LANGUAGE layout was built (`line/moodle/build-dual-language-layout.php`,
   D150): one Level section per course, a bilingual intro and broadcast, then
   an English block and a Hebrew block, each link with a description in its
   own language; course and section summaries carry both languages;
   showdescription is on.
5. The Bible now holds today's rules in the Parts themselves:
   Part 00 (the Parts are the memory; D145), Part 04 (meaning + anchor; D148),
   Part 06 (numbers on the picture, no subtitles; D146; unique names, D144),
   Part 07 (the agent looks at frames and iterates; D147), Part 08 (four made,
   two published, D149; dual-language layout, D150), Part 11 (DECISIONS is an
   index only). DECISIONS.md carries only one-line index entries.

--------------------------------------------------------------------------------
## 3. GIT

Everything is committed and pushed. The working tree is clean.
The last code commit before this handoff: ed8c0aa.

Key files added today:
- `line/ear.py` (the ear) and `line/src/attract_line/film.py` (the film line).
- `line/moodle/build-walkthrough-links.php`, `build-hebrew-edition.php`,
  `build-free-guide-links.php`, `build-dual-language-layout.php`,
  `update-english-packages.php`.
- `public/guide/silent-hill-2/` and `public/guide/silent-hill-2-he/`.
- `levels/silent-hill-2/film/<engine>/<edition>/` (pages, captions, upload,
  heard).
- The Bible's CORRECTION/ADDITION blocks, and DECISIONS D144-D150.

--------------------------------------------------------------------------------
## 4. NEXT THINGS, IN ORDER

1. NIR AND MADIE CHECK THE HEBREW ON THE LIVE SITE.
   The Guide, the toy, the Challenge, the two Hebrew descriptions, and the
   Hebrew narration. This is a wording check by a native reader (D138). If a
   phrase should be different, tell the next agent and it corrects the text
   and re-packs only the changed piece.
2. GUEST CHECKS. The two Walkthrough links play; both free Guides open with no
   login; the paid pieces ask for login/payment (correct).
3. SCORE CHECKS AFTER THE PACKAGE REFRESH. One English quiz attempt and one
   Hebrew quiz attempt in a test account: the score must still arrive on the
   Grades page (the SCORM ids stayed the same).
4. THE GOLDEN LEVEL'S REMAINING AUDITS (Part 07): A5/A6 (the route), A8
   (stands alone), A9 (voice), A10 (pictures), A12 (film sheet), and the
   `am level audit` gate. They have never been run for this Level.
5. THE ALLOWED-PROPERTIES FILE (Part 02, 2.4 item 12): the Level card now has
   `walkthrough-video-drama3-en` and `walkthrough-video-voxcpm2-he`; the line
   still has no single file listing the allowed properties. Build it, and set
   the Level card state to live.
6. THE NEXT LEVEL. Nir names the next game; the line builds plan, Guide,
   Challenge, toy and film. The standards now are: four narrations produced
   and two published (D149), unique film names by game + Boss + version
   (D144), and the dual-language Level layout (D150).
7. THE PAIRING, CAMPAIGN AND REPORT (Part 02) once ten games are researched;
   the "next Level" button.
8. THE ART HALF (Part 10): the Making Ofs and Co-op, then the front page and
   site pages.

--------------------------------------------------------------------------------
## 5. CAUTIONS

- The Moodle DATABASE changes of today (Hebrew activities, layout, refreshed
  packages) live on the serving PC. When the site moves to the other PC, use
  the normal Websites OFF / ON hand-over, never a hand copy of the database.
- Do not touch Caddy or the tunnel unless Nir says; the site is live and
  verified.
- The alternative films are archived with their exact names; never upload or
  link them.
- The English SCORM packages are current; do not "refresh" them again unless a
  package changed.

--------------------------------------------------------------------------------
## 6. THE SHORT VERSION

The four films exist. Two are published on YouTube and on the Level page. The
Level is dual language, free and paid, with the Hebrew edition live. The English
quiz slips are fixed. The Bible carries every rule of the day. Git is clean and
pushed. The next session starts with Nir's and Madie's Hebrew check, then the
remaining audits, then the next Level.

2026-12-11, Israel.
