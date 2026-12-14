SILVER TONGUE ON THE SITE HOME AND ITS OVERVIEW COMIC PAGE
date: 2026-12-14
from: DeepSeek V4.1 Flash 1017 on the laptop
to: the next builder, and Nir

WHAT WAS ASKED
Nir asked for two things on the live Moodle site:
1. A new Page for the new project, Silver Tongue, holding its overview comic.
2. A hero image at the very top of the existing site home, linked to that Page.
   The existing home page is NOT replaced; it stays below the new hero.

NOTE ON THE EARLIER HTML
The architect's earlier answer, with the HTML for the hero and the top of the
comic page, was not in this session. The hero and the Page here are built in
the site's existing Bootstrap style. If Nir pastes that earlier HTML, compare
it with these files and keep what he wants; nothing here depends on it.

WHAT IS NOW IN GIT
- attract-mode/pages/front-template.html: the Silver Tongue hero block is the
  first visible block, above SCENE 01. The whole image is a link to the Page,
  and a short Hebrew line under it says the picture opens the comic.
- attract-mode/pages/silver-tongue-template.html: the new Page content. It
  carries the hero image, the title and tagline, the one-sentence pitch, and
  the ten-panel overview grid. Panel 1 is "The Moment"; the other nine say
  "Coming soon".
- attract-mode/pages/generate.py: fills SILVER_TONGUE_HERO and
  SILVER_TONGUE_URL, and refuses to run if the silver_tongue URL is missing.
- attract-mode/line/moodle/build-three-styles.php: creates (or updates) the
  stealth Page "Silver Tongue - The Overview Comic" in the site home course,
  adds its URL to page-urls.json, and rebuilds the six style Pages and the
  site home label. It is idempotent.
- attract-mode/line/moodle/verify-after-handover.php: new checks for the Page,
  its stealth state, the hero on the site home, and the hero file on disk.
- attract-mode/public/images/silver-tongue/hero.png: a temporary placeholder,
  1600x900. Nir is making the real 16:9 hero in OpenRouter. When it is ready,
  replace this file and commit it; the same path is used everywhere, so no
  rebuild of the Page is needed.
- attract-mode/handoffs/2026-12-14-fable-silver-tongue-hero-answer.md:
  Fable's answer, saved verbatim and word for word.

HOW TO PUT IT LIVE
On the serving PC, after git pull:
    php /home/nir/strulovitz-website/attract-mode/line/moodle/build-three-styles.php
The script prints the new Page URL, for example:
    SILVER TONGUE comic https://www.strulovitz.org/mod/page/view.php?id=NN
It creates the Page if missing, updates it if present, and puts the hero block
above the old front page. It does not print a password.

WHERE THE SILVER TONGUE BIBLE LIVES
The separate repository github.com/strulovitz/silver-tongue now carries:
- story/episodes/001/answer.md: the same answer, saved verbatim.
- bible/AMENDMENTS.md: the amendment block appended verbatim.
- story/book/characters.md: the frozen cards, with the corrected NIR card.
- story/book/facts.md: the true material, including the two added facts.
- memory/LOG.md and memory/STATE.md: the dated record; the next panel to write
  is panel 1, The Moment.

MEASURED ON THIS LAPTOP
- The builder created the Page (course module id 47 here) and updated the site
  home label. The new verify checks pass.
- The seven course sort-order checks still fail on this laptop because its
  database predates the desktop fix that set the documented order 2 to 9
  (D111). That divergence is not caused by this change. The serving desktop
  has the correct order, so run the builder there to publish this page.
