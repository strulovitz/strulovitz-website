ATTRACT MODE -- NIGHT HAND-OFF -- GOLDEN LEVEL A
date: 2026-12-02 01:33 IST (written at the end of the 2026-12-01 session)
from: DeepSeek V4.1 Flash 1017 (WORKHORSE, desktop-linux)
to:   the next agent, on either PC
repository: github.com/strulovitz/strulovitz-website, branch master
folder: attract-mode/
last commit at writing: f0ea040

READ FIRST, IN THIS ORDER:
1. AGENTS.md (the short pointer at the bottom names this file).
2. This hand-off, in full.
3. bible/part-00.md, then bible/part-11.md section 11.13 (the RAG addition),
   then Part 04 (Level design) and Part 07 section 7.7 (the 16-step line).
4. research/design-review/2026-12-01-golden-level-A-design-review.md
5. research/design-review/2026-12-01-golden-level-A-plan-draft.md
6. STATE.md (website status) and DECISIONS.md D86-D89.

--------------------------------------------------------------------------------
1. WHERE WE ARE, IN ONE PARAGRAPH
--------------------------------------------------------------------------------

The website half is done and live: the desktop serves www in Moodle, the laptop
is a proven twin, and the two-way data drill passed. The focus has moved to the
science half. After a long, careful search, the first Boss is chosen: IMO 1973,
Problem 4 (the soldier, the detector of radius half the altitude, the
equilateral field). Three frontier models (Gemini 4 Carbon, GPT-6.2 Astra,
Claude Fable 5.2) were asked, independently, first for a triage and then for a
full Stage 2 plan. All three say Candidate A PASSES at load 4, conditional on
Pythagoras being school ground, and all give the same minimum length. Their
three plans were reviewed and merged into ONE golden Level plan draft. We are
NOT making three public versions; the three plans are credited design evidence.
The only missing input is the GAME: Nir will name it tomorrow. Nothing of the
Level itself is built yet: no Level card, no workshop, no Guide, no film, no
toy, no Challenge. The RAG pipeline is decided but NOT built (D89).

--------------------------------------------------------------------------------
2. WHAT WAS DONE IN THIS SESSION (2026-12-01, ending 2026-12-02 01:33)
--------------------------------------------------------------------------------

A. BIBLE changes
- D86: the anchor under a Boss is two DIFFERENT AI models solving independently
  and criticising each other; no published book is required. Applied across the
  Bible with clearly marked CORRECTION FROM NIR blocks (D87).
- D87: every correction by Nir is a marked block immediately BEFORE the
  corrected place, naming the model and the date; nothing is deleted.
- D88: for the first Levels, the planning/solving is done by the strongest
  frontier models (Claude Fable 5.2, GPT-6.2 Astra, Gemini 4 Carbon), each in
  its own chat; Nir pastes their answers; cheaper models later. In config/roles.
- D89 + Part 11, section 11.13: the future solution concept search (RAG) is
  DECIDED and fully specified, but NOT built. No GUI. No paid OCR. No Docker.
  Pins in config/rag-models. It must not delay the first Level.

B. Local model cleanup
- Deleted the local DeepSeek V4 Flash Vision model and its cache: 46 GB + logs.
  Disk went from 338 GB to 383 GB free. Qwen3.8 27B (vision, Q4_K_M, 17.7 GB)
  and llama3.2:3b are intact. Only llama.cpp code support for DeepSeek remains;
  no weights.

C. The Boss search (done; do NOT redo it)
- The IMO archive has no simple reflection problem. Kalva (John Scholes) has
  ~4,100 olympiad problems, ~2,300 with solutions, HTML + TeX; a small crawl of
  266 IMO solution pages found the candidates.
- Chosen: IMO 1973, Problem 4. Official statement:
  https://www.imo-official.org/assets/documents/problems/1973/1973_eng.pdf
  Kalva solution: https://prase.cz/kalva/imo/isoln/isoln734.html
- The statement never says "reflect"; the solution uses reflection + the
  straight line is shortest. This is the proof that we must search SOLUTIONS,
  not statements.
- The books: The IMO Compendium (all IMO 1959-2009 with solutions) + EGMO,
  Engel, Andreescu x2, Zeitz, downloaded to ~/Downloads and extracted to
  /home/nir/attract-mode-files/books/text/ (local, never Git).
- Kalva raw-material note:
  research/sources/2026-12-01-kalva-raw-material.md
- Other IMO candidates found and rejected: 1966/3 (B, 3D, load >4) and 1971/4
  (C, 3D, load >4). ToT/BAMO candidates exist in the candidate file but are not
  IMO and are not the chosen path.

D. The three frontier models (all answers saved verbatim)
Stage 1 triage (all three candidates):
  research/prompts/answers/2026-12-01-gemini-4-carbon-triage.txt
  research/prompts/answers/2026-12-01-gpt-6.2-astra-triage.txt
  research/prompts/answers/2026-12-01-claude-fable-5.2-triage.txt
Stage 2 deep plan (Candidate A only):
  research/prompts/answers/2026-12-01-gemini-4-carbon-stage2-A.txt
  research/prompts/answers/2026-12-01-gpt-6.2-astra-stage2-A.txt
  research/prompts/answers/2026-12-01-claude-fable-5.2-stage2-A.txt
The prompts themselves:
  research/prompts/2026-12-01-frontier-models-3-imo-candidates.txt (triage)
  research/prompts/2026-12-01-frontier-models-candidate-A-stage2.txt (Stage 2)

E. The consensus and the one difference
- A: 3 of 3 PASS at load 4 (Pythagoras as fragile ground). Same minimum:
  L_min = sqrt(a^2+h^2) - h/2 = ((2 sqrt(7) - sqrt(3))/4) a = about 0.89 a.
- B: Gemini FAIL (>4), Claude FAIL (>4), GPT PASS 4 conditional (cube/half-turn).
  Split; not chosen.
- C: 3 of 3 FAIL (>4).
- The coverage proof differs: Gemini vertical strips; GPT convex footprint;
  Claude three discs + corner rule. The chosen backbone is Claude's: it is the
  most concrete, with whole-number square checks for a = 8.

F. The decision for this first Level
- ONE golden Level, not three public versions. The three plans are credited
  design evidence. Three public versions would break "one game, one Level; one
  Boss, one Level" (Part 02, V10) and "one whole thing first" (Part 11, 11.1),
  triple the work, and the film would differ anyway.
- Design review:
  research/design-review/2026-12-01-golden-level-A-design-review.md
- Merged plan draft:
  research/design-review/2026-12-01-golden-level-A-plan-draft.md
- Backbone: Claude's full solution + three-disc coverage.
- Teaching language: Gemini's ruler/target-disc discovery; GPT's "free finish"
  and "one straight leg at a time" pacing.
- Four checkpoints:
  1. Mirror twin.
  2. Mirror unfold (the headline).
  3. Reach circle and the hidden half-height line.
  4. Corner rule (coverage).
- Guide: Claude's 28-page outline is the working draft; merge pages only if
  pacing demands; NEVER drop the coverage page.
- Toy: existing mirror-bounce + fixed circles; if fixed circles are not
  supported, a KIT GAP and the EXPERT decides about a small stamp toy.
- Game: TBD by Nir. The moment must be a flat reflection (wet street, still
  water, mirror, billiard cushion), single-player PC, installed on Windows,
  no skill to reach.
- Credits: the three models are credited in the design note, not as authors of
  the Level. The Level is Nir's; the line builds it.

--------------------------------------------------------------------------------
3. THE CHOSEN MATH, EXACTLY (so nobody re-derives it)
--------------------------------------------------------------------------------

Boss: IMO 1973, Problem 4.
Field: closed equilateral triangle ABC, side a, altitude h = (sqrt(3)/2) a.
Detector: closed disc of radius r = h/2 = (sqrt(3)/4) a.
Start at A; no return; two mirror-image optimal paths.
Minimum length:
  L_min = sqrt(a^2 + h^2) - h/2
        = ((2 sqrt(7) - sqrt(3))/4) a  (about 0.8899 a)
        = ((2 sqrt(21) - 3)/6) h       (about 1.0275 h).
Winning path: A -> M -> N, where M is the midpoint of the altitude from C and
N is on MB at distance h/2 from B (or the mirror path with B and C swapped).
Coverage: the three midlines cut ABC into four small equilateral triangles;
three discs of radius h/2 centred at K (midpoint of AM), M, and N cover them.
Use the corner rule: one disc that contains a triangle's three corners contains
the whole triangle. The third disc uses the helper point L = midpoint of MB and
a two-hop bound. For a = 8: h^2 = 48, r^2 = 12, |AB'|^2 = 112, L_min ~ 7.12;
coverage squares 7, 3, 4, 12, 7, 3 all <= 12; |NL| = sqrt(12) - sqrt(7) ~ 0.82;
|NF| <= 3.46, |ND| <= 2.55.
Pythagoras is treated as GROUND BUT FRAGILE. If Nir's readers do not own it,
the load is 5 and A FAILS; the plans all say so. The plan keeps the answer as
sqrt(a^2+h^2) - h/2 first, and prints 0.89 a as a stated fact.

--------------------------------------------------------------------------------
4. WHAT IS NOT DONE (do not pretend otherwise)
--------------------------------------------------------------------------------

- The game is NOT named. No Level card, no workshop, no ID, no short link.
- The line's Level tools do NOT exist yet: no `am vault`, `am route`,
  `am level`, `am pair`, `am ledger`, `am level pictures/pack/try/audit`, etc.
  Stage 4 builds the golden Level and those tools together.
- No problem card, idea cards, ground cards, route, plan card, numbers file.
- No Guide, no pictures, no Manim film, no toy, no Challenge, no audits.
- RAG is NOT built (D89); no GUI; no paid OCR; no Mathpix.
- Stage 3 leftovers on the twin: takeover's real load, weekly AMBACKUP copy,
  the unattended 03:30 nightly export and the ten-minute sync (watch).
- The unrelated AI Panorama changes in the repo (pipeline/snapshots,
  ops/pointers) are NOT ours; leave them untouched.

--------------------------------------------------------------------------------
5. NEXT SESSION, EXACT ORDER
--------------------------------------------------------------------------------

1. Pull. `git -C /home/nir/strulovitz-website pull`. The attract-mode working
   tree should be clean; do not stage the AI Panorama files.
2. Read this hand-off, the design review, and the plan draft.
3. ASK NIR FOR THE GAME. The one missing input. It must be a single-player PC
   game he has installed, with a visible flat reflection (wet street, still
   water, mirror, billiard cushion) reachable without skill. Do not choose a
   game for him. When he names it, record a dated DECISIONS entry (D90) with
   the game, the exact moment and the source of the footage.
4. Build the golden Level in the Bible's 16-step line (Part 07, 7.7), starting
   with the line tools:
   - `am vault new/find/check/tidy/report`, `am pair`, `am ledger` (Part 02).
   - `am route brief`, `am level new/brief/sync/check/status` (Part 04).
   - the kit pieces for pictures, toys and the film (Parts 05/06) as needed.
   The first golden Level builds the tools; do not invent a second architecture.
5. Create the problem card for IMO 1973/4, with the official statement and the
   two independent solutions (D86). The chosen backbone is the plan draft; the
   third model's coverage is the working proof. The route is cut from it.
6. Create the Level workshop for the named game; the plan from the plan draft;
   numbers (a = 8 for the Guide examples); Guide; pictures (text briefs first);
   Manim film; toy; Challenge; audits; live.
7. Keep the promises: every page text stands alone; no digits typed (names);
   pictures drawn by script from points; photos with credit; painted only for
   imagined scenes; every checkpoint ends with something to do; no "clearly";
   no promise the teenager will solve the Boss.
8. After the Level is live: the Fable/Expert report, the bill, STATE, and the
   next Level. Do not build RAG until Nir says; do not build a GUI.

--------------------------------------------------------------------------------
6. RULES AND TRAPS (learned the hard way)
--------------------------------------------------------------------------------

- One game, one Level; one Boss, one Level; one golden example first.
- Nir is not in the line: he chooses the game, answers A/B/C, records, uploads.
- Two different AI models settle the Boss's solution (D86); a published
  solution is only an extra check; no book required.
- Pythagoras is fragile ground. If the audience lacks it, A fails (load 5).
- The mirror is HIDDEN (the half-height line); do not introduce it as a wall.
- The coverage check is the fourth idea; never cut it. Whole-number squares.
- Statement readings: closed disc, no return, two mirror-image paths.
- The military theme may need a neutral retelling; keep the official text.
- No GUI. No paid OCR. No Mathpix. No Docker. No Node. No second database.
  Books, page images and any index stay local, never Git.
- The RAG is decided but not built; do not let it delay the Level.
- The three Stage 2 plans are evidence, not three products; credit them.
- Do not re-run the three frontier models; all their answers are saved.
- Do not re-open the Boss search; A is chosen. B and C are rejected.
- The ToT/BAMO candidates remain in the candidate file as alternatives only.
- The laptop twin/website is in a good state; do not touch the live site
  unless Nir asks.

--------------------------------------------------------------------------------
7. QUICK FILE MAP
--------------------------------------------------------------------------------

Bible:
  bible/part-11.md, section 11.13 (RAG addition, D89)
  bible/part-00.md, AM-LAW 7 (D86) and AM-LAW 19 (D87)
  DECISIONS.md: D86, D87, D88, D89
  config/roles (D82, D88); config/rag-models (D89 pins)
  STATE.md (website and project state)

Golden Level A:
  research/design-review/2026-12-01-golden-level-A-design-review.md
  research/design-review/2026-12-01-golden-level-A-plan-draft.md
  research/boss-candidates/2026-12-01-mirror-boss-candidates.md
  research/sources/2026-12-01-kalva-raw-material.md
  research/prompts/answers/2026-12-01-*.txt (six model answers)

Sources:
  https://www.imo-official.org/assets/documents/problems/1973/1973_eng.pdf
  https://prase.cz/kalva/imo/isoln/isoln734.html

Big files (local, not Git):
  /home/nir/attract-mode-files/books/ (six books, text extracted)
  /home/nir/attract-mode-files/raw/ (official PDFs, Kalva, examples)

--------------------------------------------------------------------------------
8. THE ONE-LINE STATUS FOR NIR
--------------------------------------------------------------------------------

One golden Level A is designed and merged (IMO 1973/4; load 4; three frontier
plans as evidence). The only missing input is the GAME. Tomorrow: Nir names it;
then build the Level tools and the Level. Good night.
