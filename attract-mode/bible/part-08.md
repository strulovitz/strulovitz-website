================================================================================
ATTRACT MODE -- THE BIBLE -- PART 08 OF 11
MOODLE
Version 2.0, folded on 11 November 2026
Obeys Parts 00 to 07 and section 8.2 below.
================================================================================

HOW TO READ THIS PART

Moodle is the website. This Part says how it is laid out, where
its installation goes wrong, how a parent pays, and how a
finished Level gets into it. Section 8.3 is the example. Read it
first.

The names of Moodle's settings are written from memory. The
EXPERT writes the exact clicks on the day, from what the screen
shows. Section 8.10 tests everything that matters.

This file is saved VERBATIM at: attract-mode/bible/part-08.md

--------------------------------------------------------------------------------
8.1 WHAT MOODLE DOES, AND WHAT IT NEVER DOES
--------------------------------------------------------------------------------

1. It shows everything: the front page, the departments, the
   Levels.
2. It keeps what only it can keep: accounts, payments, scores.
3. It is never the source. Every text, every film address and
   the whole layout come from the files in Git, put in by a
   script. Nobody types content into Moodle by hand.
4. No extra plugin and no extra theme.

--------------------------------------------------------------------------------
8.2 DECISIONS, CHANGES, FROM MEMORY
--------------------------------------------------------------------------------

Added to attract-mode/DECISIONS.md :

Decided by Nir, 11 November 2026:
D54. Insert Coin costs 5 US dollars, once. Access is for ever, and
     includes every Challenge added later. The line on its page: "5
     dollars, once. The price of one coffee. Yours for ever."

Chosen for Nir by the author of this Part; Nir may reverse any:
D47. A department is one free Moodle course, open to guests. It
     appears when its first Level is live. A Level is one
     section of it.
D48. All Challenges are in ONE paid course. Its public name is
     Insert Coin.
D49. One family, one account. The parent's progress page is the
     Grades page of that account.
D50. A script builds everything in Moodle through Moodle's own
     functions. Nir drops in the two packages of each Level.
D51. A Challenge may be tried any number of times. The highest
     score counts.
D52. Badges wait.
D53. Nobody who bought can see who else bought.

===============================================================================
CORRECTION FROM NIR -- BEGIN
written by: DeepSeek V4.1 Flash 1017, 2026-12-03, with Nir's permission.
What Nir means: the toy and the Challenge (the quiz) are separate SCORM packages,
both in Insert Coin. The free course is Free Play. The category lists Free Play
first, Insert Coin second.
Why: the old change item still said "The Challenge, with the toy"; that was the
old combined design.
How it now stands: the CHANGES list below is read with this correction. Wrong
wording: "1. Part 04, section 4.1: ... The Challenge, with the toy, sits in Insert
Coin."
===============================================================================
CORRECTION FROM NIR -- END
===============================================================================
CHANGES. Where an earlier Part disagrees, this section wins.
1. Part 04, section 4.1: the Attract, the Guide and the
   Walkthrough sit in the Level's section of its department.
   The Challenge, with the toy, sits in Insert Coin.
2. AM-LAW 11: Moodle is rebuilt from the files by one command,
   except for the packages, which Nir drops in.
3. AM-LAW 15: the public words also include Insert Coin.
4. Part 00, section 0.7: badges come later (Part 11).
FROM MEMORY. Each is confirmed by a test of 8.10 or on the day.
1. Moodle's PayPal takes ONE payment. It cannot charge every
   month by itself.
2. "Enrolment on payment" can give access with no end date.
3. A zip file dragged onto a course page in edit mode can be
   added as a SCORM package.
4. Behind a tunnel, Moodle's settings file needs the line
   sslproxy.
5. A section of a course has its own address.
6. Moodle turns a plain YouTube address into a player.
7. Moodle has its own age check at sign-up.
8. Replacing a package keeps the earlier scores, if the
   identifiers in its manifest stay the same.

--------------------------------------------------------------------------------
8.3 THE EXAMPLE: A STRANGER AND A PARENT
--------------------------------------------------------------------------------

A. A STRANGER. Maya, 15, gets a link from a friend:
   www.strulovitz.org/am/go/example . Her phone opens the
   Level's page. Nobody asks her to sign in. She sees:

       How does the puddle know what the sign looks like?
       [ the Attract, ready to play ]
       Guide
       [ the Walkthrough, ready to play ]
       The toy and the Challenge of this Level are in
       Insert Coin.

   She plays the clip, opens the Guide and presses Next.

B. A PARENT. Her father opens Insert Coin. He reads what is
   inside, and the price. He presses the pay button. Moodle asks
   him to make an account: his email, a password, a nickname for
   his daughter. He ticks: "I am an adult. This account is
   mine." An email arrives, and he presses its link. He pays
   with PayPal. The Challenges open at once.

C. Maya plays the toy and answers the eight questions: 6 of 8.

D. That evening the father signs in with the same account and
   opens Grades. One line for each Challenge, with its score.

E. WHAT NOBODY CAN DO: write to Nir through the site; see who
   else bought; find Maya's real name.

--------------------------------------------------------------------------------
===============================================================================
CORRECTION FROM NIR -- BEGIN
written by: DeepSeek V4.1 Flash 1017, 2026-12-03, with Nir's permission.
What Nir means: the Pieces of Eight course emoji is the Money Bag 💰, because the
treasure chest 🪎 does not display correctly. Each course keeps its own unique
emoji: Free Play 🎮, Insert Coin 🪙, Loot & Booty 🏴‍☠️, Pieces of Eight 💰, Open Bench
🛠️, Simulation Vault 🕹️, The 2024 Snapshot 🗞️, Frontiers of Today 🚀.
Why: the true treasure chest emoji is newer than the fonts; it showed as a box.
How it now stands: 0.6, Part 08, 8.4 and D110 are read with this correction. D120.
Wrong wording: "Pieces of Eight 🪎".
===============================================================================
CORRECTION FROM NIR -- END
===============================================================================
===============================================================================
===============================================================================
CORRECTION FROM NIR -- BEGIN
written by: DeepSeek V4.1 Flash 1017, 2026-12-06, with Nir's permission.
What Nir means: the payment design is the HUB. ONE course called Membership holds
the 16.50 ILS payment (Enrolment on payment). The four paid courses each have ONE
"Course meta link" pointing to Membership. A visitor pays once in Membership and
is enrolled in all four by meta enrolment. The pay button is not inside the four
courses; each of the four course summaries carries a "Pay once, open all four"
link to /enrol/index.php?id=(Membership course id).
Why: Moodle refuses circular meta links. The old wording "each of the four paid
courses has its own PayPal instance and is meta-enrolled from the other three"
is a circle and does not work. The hub is one-way: the four point to Membership,
and Membership points to nothing.
How it now stands: this block supersedes every payment wording below, including
"ONE payment in Insert Coin unlocks all four" and "each is meta-enrolled from the
other three". Part 00, 0.6, 8.8 and STATE.md are read with this block. D127.
Wrong wording: "Each of the four paid courses has its own 5-dollar PayPal instance,
and each is meta-enrolled from the other three paid courses." and "ONE payment in
Insert Coin unlocks all four paid courses."
===============================================================================
CORRECTION FROM NIR -- END
===============================================================================
===============================================================================
CORRECTION FROM NIR -- BEGIN
written by: DeepSeek V4.1 Flash 1017, 2026-12-03, with Nir's permission.
What Nir means: the one payment does NOT have to be in Insert Coin. It can be in
ANY of the four paid courses. If the user pays money in any one of these courses,
then all four paid courses are available to him. There is no longer a special
status to any one paid course (including Insert Coin). The four paid courses are
peers. Attract Mode stays the project name and the studio; it is not a course and
not a payment status.
Why: a payment in one of the four paid courses must unlock all four; no single paid
course is the special door.
How it now stands: 0.6, Part 08, 8.4 and 8.8 are read with this correction. Each of
the four paid courses has its own 5-dollar PayPal instance, and each is meta-
enrolled from the other three paid courses, so any one payment unlocks all four.
Wrong wording: "ONE payment in Insert Coin unlocks all four paid courses." and
"The payment door is Insert Coin."
===============================================================================
CORRECTION FROM NIR -- END
===============================================================================
===============================================================================
CORRECTION FROM NIR -- BEGIN
written by: DeepSeek V4.1 Flash 1017, 2026-12-03, with Nir's permission.
What Nir means: the category names carry their emojis: 🎒 For School, 🪖 For
Military, 💼 For Career, 💡 For Life. The course names carry their emojis: Free Play
🎮, Insert Coin 🪙, Loot & Booty 🏴‍☠️, Pieces of Eight 🪎, Open Bench 🛠️,
Simulation Vault 🕹️, The 2024 Snapshot 🗞️, Frontiers of Today 🚀. In each
category the free course stands above the paid. The categories stand in age order:
school, military, career, startup.
Why: the emojis are the public vocabulary; the teenager sees the door before the
sentence, and the age order is the order in which a person meets the studio.
How it now stands: 0.6 and Part 08, 8.4 are read with this correction. Wrong
wording: the four-door block names the categories without their emojis and the old
career pair.
===============================================================================
CORRECTION FROM NIR -- END
===============================================================================
===============================================================================
CORRECTION FROM NIR -- BEGIN
written by: DeepSeek V4.1 Flash 1017, 2026-12-03, with Nir's permission.
What Nir means: the career pair is Open Bench (free) and Simulation Vault (paid).
The open course is Open Bench; the closed vault is Simulation Vault. The free Open
Bench holds the makers and DIY sources; the paid Simulation Vault holds the small
projects in simulation software.
Why: the open course is the open bench, and the closed vault is the simulation
vault; the old pair had them the other way.
How it now stands: the career block below is read with this correction. Wrong
wording: "The career pair is Simulation Vault (free) and Open Bench (paid)."
===============================================================================
CORRECTION FROM NIR -- END
===============================================================================
===============================================================================
CORRECTION FROM NIR -- BEGIN
written by: DeepSeek V4.1 Flash 1017, 2026-12-03, with Nir's permission.
What Nir means: Loot & Booty (the military free course) holds SIX Kali Linux
tutorials, parts 1, 1.5, 2, 3, 4 and 5, each one URL activity with its own page,
and the first footsteps. The six addresses are live in the free course now; the
five in the block below is corrected to six.
Why: the six are the free cyber on-ramp; he gave the six addresses.
How it now stands: 8.4 and Part 10 are read with this correction. D119. Wrong
wording: "the five Kali Linux tutorials".
===============================================================================
CORRECTION FROM NIR -- END
===============================================================================
===============================================================================
CORRECTION FROM NIR -- BEGIN
written by: DeepSeek V4.1 Flash 1017, 2026-12-03, with Nir's permission.
What Nir means: Loot & Booty (the military free course) holds the five Kali Linux
tutorials, each one URL activity, and the first footsteps; the five addresses are
Nir's to bring. The category pictures and the course pictures we made are
PLACEHOLDERS; Nir will give the real graphics later. The names and descriptions
are final; the pictures are not.
Why: the five tutorials are the free cyber on-ramp; he is making the graphics
himself.
How it now stands: 8.4, 8.6 and Part 10 are read with this correction. D114/D115.
Wrong wording: the free military course has no ready section for the five
tutorials; the pictures are final.
===============================================================================
CORRECTION FROM NIR -- END
===============================================================================
===============================================================================
CORRECTION FROM NIR -- BEGIN
written by: DeepSeek V4.1 Flash 1017, 2026-12-03, with Nir's permission.
What Nir means: the home page carries the eight courses as a flat ordered list,
after the four doors: Free Play, Insert Coin, Loot & Booty, Pieces of Eight, Open
Bench, Simulation Vault, The 2024 Snapshot, Frontiers of Today. Simulation Vault is
the sixth course. The My courses page is a different page, and Moodle sorts it by
last access; the home page is the one that carries the order. The global course
sortorder is 2 to 9, with the site course at 1. The category pages keep the free
course above the paid.
Why: he saw Simulation Vault third on My courses and thought the home page was
wrong; the home page now shows the eight courses in the order.
How it now stands: 8.4 is read with this correction. Wrong wording: the four-door
block only names the course pairs and does not carry the flat eight-course list.
===============================================================================
CORRECTION FROM NIR -- END
===============================================================================
===============================================================================
CORRECTION FROM NIR -- BEGIN
written by: DeepSeek V4.1 Flash 1017, 2026-12-03, with Nir's permission.
What Nir means: the front page and category pages show FOUR categories: school,
military, career, startup. Each category holds ONE free course above ONE paid
course. The school pair is Free Play (free) and Insert Coin (paid). The military
pair is Loot & Booty (free) and Pieces of Eight (paid). The career pair is
Simulation Vault (free) and Open Bench (paid). The startup pair is The 2024
Snapshot (free) and Frontiers of Today (paid). The free courses are open to guests;
the paid courses are closed until paid. ONE payment in Insert Coin unlocks ALL
FOUR paid courses, through meta enrolment from Insert Coin. Each category and each
course has its own picture and a short 2-3 sentence marketing description with
emojis. The front page lists the four doors and the one payment.
Why: four doors, one key; a first-time visitor must understand the whole studio,
not think it is one problem with one game.
How it now stands: 8.4, 8.6 and 8.8 are read with this correction and D106/D107.
The old "one free course per department" and "one paid course Insert Coin with all
Challenges" are corrected. Nothing is deleted.
===============================================================================
CORRECTION FROM NIR -- END
===============================================================================
===============================================================================
CORRECTION FROM NIR -- BEGIN
written by: DeepSeek V4.1 Flash 1017, 2026-12-03, with Nir's permission.
What Nir means: the front page's static text and pictures sit ABOVE the course
and category list, in a Text and media area inside the site home's topic section.
The setting is "Include a topic section" (stored as numsections). The default Boost
theme does not show the site home summary there; this label is the visible thing.
The heading and the 2-3 marketing sentences are Nir's own words; the pictures are
ours.
Why: the Google AI steps are right for the UI; the site home is a special course,
so a script sets numsections and adds one label, not the site summary.
How it now stands: 8.4 is read with this rule. The builder is
attract-mode/line/moodle/build-front-page.php; the front page shows the banner and
the text above the course list.
===============================================================================
CORRECTION FROM NIR -- END
===============================================================================
===============================================================================
CORRECTION FROM NIR -- BEGIN
written by: DeepSeek V4.1 Flash 1017, 2026-12-03, with Nir's permission.
What Nir means: every link to a game video is named by the game and the problem
with its year, never "watch the video". Under it, 2-3 plain marketing sentences.
The free course's video link is "Silent Hill 2 (2024) — IMO 1973, Problem 4: The
Soldier and the Detector".
Why: the name tells the visitor what the thing is; the marketing makes them want
to enter.
How it now stands: 8.4 is read with this rule. The video link's name and its
description are filled from the Level's own words.
===============================================================================
CORRECTION FROM NIR -- END
===============================================================================
===============================================================================
CORRECTION FROM NIR -- BEGIN
written by: DeepSeek V4.1 Flash 1017, 2026-12-03, with Nir's permission.
What Nir means: every link that opens the Guide or the Challenge is a large button
with a border and a shadow, and its words say what it does -- "Open the Guide",
"Open the toy and the Challenge". Never plain text and never a black bar that does
not look like a button. The visitor must not have to guess that it can be pressed.
Why: the Guide is the thing he worked hardest on; a visitor must see at once that
it opens.
How it now stands: 8.4 is read with this rule. The button's look is one file,
look.css, chosen by the EXPERT; it is never black-on-black.
===============================================================================
CORRECTION FROM NIR -- END
===============================================================================
8.4 THE LAYOUT
--------------------------------------------------------------------------------

===============================================================================
ADDITION FROM NIR -- BEGIN
written by: DeepSeek V4.1 Flash 1017, 2026-12-11, with Nir's permission.
This is an ADDITION, not a correction. D150.
What Nir means: EVERY LEVEL PAGE IS DUAL LANGUAGE, in this shape:
1. One Level section per course.
2. At its top, one introduction and the game broadcast, in both languages.
   The broadcast keeps its English audio; there is no Hebrew dub of the game.
3. A clear ENGLISH block: every English link of that Level, each with a short
   description in English.
4. A clear HEBREW block: every Hebrew link, each with a short description in
   HEBREW, translated from the English one. No Hebrew link carries an English
   description, and no English link carries a Hebrew one.
5. Free course: the broadcast; the Guide (SCORM) and its open-to-guests copy;
   the Walkthrough. Paid course: the toy and the Challenge.
6. The course summary and the section summary carry both languages.
7. The descriptions are shown on the course page (showdescription on), so the
   visitor reads what a link is before opening it.
Why: this is a dual-language project; a Hebrew link with an English
description is not a Hebrew edition. The visitor must see two clean blocks,
each in its own language, not a mixed list.
How it now stands: 8.4 is read with this block; the two-edition ADDITION below
(D138) and the two-published-films rule (D149) stand. Nothing is deleted.
===============================================================================
ADDITION FROM NIR -- END
===============================================================================

===============================================================================
ADDITION FROM NIR -- BEGIN
written by: DeepSeek V4.1 Flash 1017, 2026-12-10, with Nir's permission.
This is an ADDITION, not a correction. D138.
What Nir means: every Level exists in Moodle as TWO editions, an English one and
a Hebrew one, side by side. The same holds for every Guide, Challenge, toy, film,
section and package. The English edition is the source; the Hebrew edition is the
local edition. A visitor can switch between the two. How the two editions are
laid out (two sections, two courses or another arrangement) is the EXPERT's
design, written down before it is built; it must never hide one edition behind a
login that the free one does not need.
Why: the site serves Israeli teenagers in Hebrew and the world in English.
How it now stands: 8.4 and the later sections of this Part are read with this
block. Nothing is deleted.
===============================================================================
ADDITION FROM NIR -- END
===============================================================================

===============================================================================
CORRECTION FROM NIR -- BEGIN
written by: DeepSeek V4.1 Flash 1017, 2026-12-11, with Nir's permission.
What Nir means: the Level's Moodle page shows TWO walkthrough links, side by
side, both in the free section:
  "Walkthrough -- Drama 3, English (best)"
  "Walkthrough -- VoxCPM2, Hebrew (best)"
The two alternatives are produced and archived, but they are not linked in
Moodle and not shown to the visitor.
Why: produce four, use two; four links confuse the visitor.
How it now stands: this block corrects the D143 ADDITION below. Nothing is
deleted.
Wrong wording: "the Level's Moodle page shows FOUR links, side by side, ...
All four sit in the free Level section. ... No link is hidden."
===============================================================================
CORRECTION FROM NIR -- END
===============================================================================
===============================================================================
ADDITION FROM NIR -- BEGIN
written by: DeepSeek V4.1 Flash 1017, 2026-12-10, with Nir's permission.
This is an ADDITION, not a correction. D143.
What Nir means: the Level's Moodle page shows FOUR links, side by side, each
labelled, and the visitor chooses:
"Walkthrough -- Drama 3, English (best)"
"Walkthrough -- VoxCPM2, English (alternative)"
"Walkthrough -- VoxCPM2, Hebrew (best)"
"Walkthrough -- Drama 3, Hebrew (alternative)"
All four sit in the free Level section. The two text editions of D138 stay. No
link is hidden and no default is imposed; the labels say best or alternative.
Why: the visitor should pick the voice and language that fits.
How it now stands: 8.4 and the Level page builder are read with this block; the
four links are part of the layout designed before it is built. Nothing is deleted.
===============================================================================
ADDITION FROM NIR -- END
===============================================================================

THE FRONT PAGE, from the top:
1. The name Attract Mode, and the tagline.
2. The newest Level: its question and its Attract, ready to
   play.
3. The departments: Moodle's list of courses, each with one
   sentence and a picture.
4. Insert Coin.

THE MENU: Departments, All Levels, By school topic, Insert
Coin, Art, About Nir, The Prequels. The menu word Art leads to the
four art departments and to Co-op.

SITE PAGES, made by the script from files in Git:
1. All Levels -- every Level with its game, its question and
   its link. This is the door "by game".
2. By school topic -- the parent's door, from the topic cards
   (Part 02, 2.6).
3. About Nir -- his story (Part 00, 0.2).
4. Corrections -- from corrections.md (Part 07, 7.8).
5. Privacy -- what is kept (an email, a nickname, scores), that
   there is no advertising, and how to have an account deleted.
6. Co-op -- the paid hour with Nir (Part 10, 10.7).

===============================================================================
CORRECTION FROM NIR -- BEGIN
written by: DeepSeek V4.1 Flash 1017, 2026-12-03, with Nir's permission.
What Nir means: the free course is "Free Play", ONE course for all STEM topics,
with one section for each Level. The paid course is "Insert Coin", ONE course for
all STEM topics. The category page lists Free Play first and Insert Coin second.
Each course has a short 2-3 sentence marketing description for a first-time
visitor, with emojis, saying what the course is.
Why: the old "one free course per department" made a stranger think the whole site
was one problem with one game.
How it now stands: 8.3 and 8.4 are read with this correction. Wrong wording:
"A DEPARTMENT. One free course. One section for each Level, each
on its own page."
===============================================================================
CORRECTION FROM NIR -- END
===============================================================================
A DEPARTMENT. One free course. One section for each Level, each
on its own page. The section's title is the hook's question.
Inside, in this order: the Attract; the Guide; the Walkthrough;
one line that points to Insert Coin.

INSERT COIN. One paid course. One section for each department.
In it, one Challenge for each Level, named by the Level's
question. Its summary says what is inside and how many
Challenges there are today.

STUDIO WORDS. Moodle says "courses". With Moodle's own language
tool, the EXPERT renames the few words a visitor meets on the
way to a Level, for example "Available courses" to
"Departments". At most ten.

THE LOOK. Moodle's standard theme, with the colours of
look.css .

--------------------------------------------------------------------------------
8.5 INSTALLING: WHERE IT GOES WRONG
--------------------------------------------------------------------------------

The order is in Part 01, section 1.9, item 4. These are the
places where an installation behind a tunnel fails.

1. THE ADDRESS. Moodle is installed with
   https://www.strulovitz.org from the first minute.
2. THE TUNNEL. The visitor speaks https to Cloudflare. Caddy
   speaks plain http to Moodle. Moodle must be told, with the
   line sslproxy in its settings file. Without it the site
   turns in circles or loads without its styles.
3. THE VISITOR'S ADDRESS. Moodle must see the visitor's own
   address, which Cloudflare passes on. Otherwise every visitor
   looks like one person, and one wrong password locks out
   everybody.
4. THE WEB SERVER. Caddy answers /am/ itself. Everything else
   goes to Moodle's "public" folder, with PHP running as Nir's
   user. What matches no file goes to Moodle's router.
5. PHP. Moodle's own environment page must show no warning.
   Uploads of at least 20 MB are allowed.
6. THE DATABASE. Its own database and its own user, in full
   Unicode.
7. THE ADMIN PASSWORD. Nir chooses it and types it himself.
8. THE CLOCK. Moodle's clock runs every minute, on the serving
   PC only (Part 09).
9. English only.

--------------------------------------------------------------------------------
===============================================================================
CORRECTION FROM NIR -- BEGIN
written by: DeepSeek V4.1 Flash 1017, 2026-12-03, with Nir's permission.
What Nir means: the SHORT website name is סטרולוביץ and stays. The LONG website
name is סטרולוביץ - קסם ה AI. The long name is the site full name, shown in the
home page H1; the short name is Moodle's short name, shown in the browser title
and the navbar. The project and studio heading Attract Mode stays as the project
name.
Why: the website is his family name; the long name says what it is.
How it now stands: Part 01, 1.1 D7 and Part 08, 8.3/8.4 are read with this
correction. D122. Wrong wording: the site full name and short name are both
סטרולוביץ.
===============================================================================
CORRECTION FROM NIR -- END
===============================================================================
===============================================================================
CORRECTION FROM NIR -- BEGIN
written by: DeepSeek V4.1 Flash 1017, 2026-12-03, with Nir's permission.
What Nir means: the browser title shows the LONG website name, סטרולוביץ - קסם ה AI,
on the front page and on every course page. The SHORT website name stays
סטרולוביץ in the navbar. The built-in Moodle setting sitenameintitle is fullname;
no PHP is hacked. The project and studio heading Attract Mode stays as the project
name.
Why: the long name says what the website is; the short name is the family name in
the navbar.
How it now stands: 8.6 and Part 01, 1.1 D7 are read with this correction. D123.
Wrong wording: the browser title shows the short name only.
===============================================================================
CORRECTION FROM NIR -- END
===============================================================================
===============================================================================
CORRECTION FROM NIR -- BEGIN
written by: DeepSeek V4.1 Flash 1017, 2026-12-03, with Nir's permission.
What Nir means: the BROWSER TITLE goes back to the short website name, like before:
"ראשי | סטרולוביץ" on the front page and "קורס: ... | סטרולוביץ" on a course page.
The LONG website name, סטרולוביץ - קסם ה AI, appears in the TOP HEADER, in the same
row as the top menu, through the navbar brand. No pipe and no English-in-Hebrew mix
in the browser title. No PHP is hacked; the header text is added through Moodle's
built-in Additional HTML CSS on the navbar brand.
Why: the long name mixed with English AI and the pipe broke the browser title; the
top header is the right place for the long name.
How it now stands: 8.6 is read with this correction. D124. Wrong wording: the
browser title shows the long name.
===============================================================================
CORRECTION FROM NIR -- END
===============================================================================
===============================================================================
CORRECTION FROM NIR -- BEGIN
written by: DeepSeek V4.1 Flash 1017, 2026-12-03, with Nir's permission.
What Nir means: language autodetection is OFF and the language menu is OFF. A
private window whose browser speaks English still sees Hebrew, because the site
default, the guest account and the site home course are Hebrew; the browser's
Accept-Language never overrides. The language menu is not the fix and is hidden.
Why: a logged-out visitor saw English in a private window because autodetection
followed the browser's English; the site default alone was not enough.
How it now stands: 8.6 is read with this correction. D118. Wrong wording: the
language menu is how a guest reaches Hebrew.
===============================================================================
CORRECTION FROM NIR -- END
===============================================================================
===============================================================================
CORRECTION FROM NIR -- BEGIN
written by: DeepSeek V4.1 Flash 1017, 2026-12-03, with Nir's permission.
What Nir means: the guest account and the site home course are set to Hebrew, so a
visitor who is not logged in sees Hebrew by default, not English. The guest user's
language preference must not be English. The language menu stays, but the default
is Hebrew.
Why: a logged-out visitor saw English because the guest account had en; the site
default alone was not enough.
How it now stands: 8.6 is read with this correction. D117. Wrong wording: the site
default alone makes every guest see Hebrew.
===============================================================================
CORRECTION FROM NIR -- END
===============================================================================
===============================================================================
CORRECTION FROM NIR -- BEGIN
written by: DeepSeek V4.1 Flash 1017, 2026-12-03, with Nir's permission.
What Nir means: the Hebrew language pack is INSTALLED. The site default is Hebrew;
the admin account and every course page are Hebrew; the live site answers
dir="rtl" lang="he"; the UI menus and buttons are Hebrew; no theme change. The
course text, category names and course names are still English until we convert
them piece by piece, starting with school. The English source stays in Git; the
Hebrew is the local edition.
Why: local Israeli teenagers; he approved our Hebrew.
How it now stands: 8.6 is read with this correction. D108/D112. Wrong wording:
the pack was only planned, not installed.
===============================================================================
CORRECTION FROM NIR -- END
===============================================================================
===============================================================================
CORRECTION FROM NIR -- BEGIN
written by: DeepSeek V4.1 Flash 1017, 2026-12-03, with Nir's permission.
What Nir means: the Hebrew language pack is installed, the site can be switched to
Hebrew, each course can be set to Hebrew, and RTL works. The English text stays the
source; the Hebrew is the local edition for teenagers in Israel. The Hebrew text is
written by a Hebrew-capable model and checked by a native reader (Nir or Madie).
The recommended order is in config/hebrew: Claude Fable 5.2 first, GPT-6.2 Astra
second, Gemini 4 Carbon third. The local Qwen3.8 27B is not a Hebrew specialist.
Why: local Israeli teenagers are much more likely to want and pay for courses in
their own language; the friendly Hebrew voice is the advantage over school.
How it now stands: 8.6 is read with this correction. Wrong wording: "Public
language: English."
===============================================================================
CORRECTION FROM NIR -- END
===============================================================================
===============================================================================
CORRECTION FROM NIR -- BEGIN
written by: DeepSeek V4.1 Flash 1017, 2026-12-06, with Nir's permission.
What Nir means: sign-up is simple and in Hebrew. Moodle's built-in email sign-up
with email confirmation is on. The sign-up page carries only the Hebrew
instructions text Nir gave; there is NO adult tick box and NO Moodle age check.
Cloudflare puts a Managed Challenge on /login/signup.php to stop robots. Accounts
still belong to an adult, and the teenager is still a nickname (AM-LAW 14); the
rule is in the words, not in a tick box. D53 applies to One Coin: the student
role may not see the participants list or other profiles (moodle/course:
viewparticipants and moodle/user:viewdetails are prohibited on One Coin).
Why: robots must not use our Gmail to send confirmation mails to strangers, and a
beginner parent must not face extra hurdles.
How it now stands: 8.6 Accounts items 3 and 4, and the PRIVACY list, are read with
this block. D133, D134. Wrong wording: "To sign up, one box must be ticked: I am
an adult... Moodle's own age check is switched on."
===============================================================================
CORRECTION FROM NIR -- END
===============================================================================
8.6 THE SETTINGS THAT MATTER
--------------------------------------------------------------------------------

GUESTS. A visitor is let in as a guest with no click. Every
department allows guests, with no password. In the departments
Moodle remembers nothing, for anybody. What is remembered is in
Insert Coin.

ACCOUNTS.
1. A parent makes the account, and confirms it by email.
2. The sign-up page says: "First name: a nickname for your
   teenager. Surname: one letter is enough."
3. To sign up, one box must be ticked: "I am an adult. This
   account is mine. The nickname is not a real name."
4. Moodle's own age check is switched on.
5. THE SIGN-UP PAGE IS GUARDED at Cloudflare by a challenge.
   Without it, robots use our sign-up to send our confirmation
   mail to strangers, and the mail service closes our account.

PRIVACY (AM-LAW 14).
1. Switched off: messages, forums, comments, blogs, notes, the
   mobile app's door, outside web services, badges.
2. NOBODY WHO BOUGHT CAN SEE WHO ELSE BOUGHT. In Insert Coin, a
   player may not see the list of participants or anybody
   else's profile.
3. Profiles are not public. Emails are hidden.
4. DELETING. A parent writes to the contact address. The agent
   deletes the account with Moodle's own privacy tool.

PACKAGES. Set once, for the whole site: a package opens in the
same window, at its first page, with no contents list and no
Moodle buttons inside it, at full width.

PROGRESS. In Insert Coin, each Challenge gets a tick when it
has a score. The Grades page lists the scores.

--------------------------------------------------------------------------------
===============================================================================
CORRECTION FROM NIR -- BEGIN
written by: DeepSeek V4.1 Flash 1017, 2026-12-06, with Nir's permission.
What Nir means: mail is sent through Gmail SMTP from nir.strulovitz@gmail.com.
Set smtp.gmail.com, port 587, TLS, username nir.strulovitz@gmail.com; the no-reply
and From address are the same Gmail address. Nir types the Google App Password
himself into Moodle's outgoing mail page; the agent never sees it. Then run test
T5 of 8.10.
Why: a home PC cannot deliver mail by itself, and this is the free account Nir has.
How it now stands: 8.7 is read with this block. D128. Wrong wording: "An outside
mail service sends it... The sender is no-reply@strulovitz.org."
===============================================================================
CORRECTION FROM NIR -- END
===============================================================================
8.7 EMAIL
--------------------------------------------------------------------------------

Moodle must send two kinds of mail: the confirmation, and the
forgotten password. A home connection cannot deliver mail.

1. An outside mail service sends it. The EXPERT proposes one,
   after a search that Nir carries: free or nearly free for a
   few hundred mails a month.
2. OWNER ACTS: Nir opens the account there; adds, at
   Cloudflare, the records the service asks for, so that mail
   from strulovitz.org is believed; and types the service's
   password into Moodle's mail settings.
3. The sender is no-reply@strulovitz.org . The contact address
   for parents is Nir's choice. It stands on the Privacy page.

--------------------------------------------------------------------------------
===============================================================================
===============================================================================
CORRECTION FROM NIR -- BEGIN
written by: DeepSeek V4.1 Flash 1017, 2026-12-06, with Nir's permission.
What Nir means: this block corrects the "payment door is Insert Coin" and "the
other three are meta-enrolled from Insert Coin" wording below. The design is the
HUB: one Membership course holds the 16.50 ILS payment; the four paid courses each
meta-link to Membership; each of the four summaries carries a "Pay once, open all
four" link. The four point to Membership; Membership points to nothing.
Why: Moodle refuses circular meta links; the old wording was a circle or a single
special door.
How it now stands: superseded by the hub block above and D127. Wrong wording: "The
payment door is Insert Coin in school" and "The other three paid courses are
meta-enrolled from Insert Coin".
===============================================================================
CORRECTION FROM NIR -- END
===============================================================================
===============================================================================
CORRECTION FROM NIR -- BEGIN
written by: DeepSeek V4.1 Flash 1017, 2026-12-03, with Nir's permission.
What Nir means: there are FOUR paid courses, one in each category. The payment door
is Insert Coin in school. ONE payment of 5 dollars, once, unlocks ALL FOUR paid
courses. The other three paid courses are meta-enrolled from Insert Coin: when a
player pays in Insert Coin, the meta enrolment carries them into Pieces of Eight,
Open Bench and Frontiers of Today. The free courses stay free and open to guests.
The highest score still counts; no account sees another. If Nir later wants the
payment button on all four, a small shared payment/cohort plugin is needed; tell
him before building it.
Why: one key for four doors; he does not want four payments.
How it now stands: 8.6 and 8.8, D48/D54 are read with this correction. Wrong
wording: "All Challenges are in ONE paid course. Its public name is Insert Coin."
and "Insert Coin costs 5 US dollars, once. Access is for ever, and includes every
Challenge added later."
===============================================================================
CORRECTION FROM NIR -- END
===============================================================================
===============================================================================
CORRECTION FROM NIR -- BEGIN
written by: DeepSeek V4.1 Flash 1017, 2026-12-06, with Nir's permission.
What Nir means: the paid hub course is public now and is called One Coin 🔑
(course 11). The price is 16.50 ILS, shown to the public as "5 דולר (16.50 ₪)".
The four paid courses (Insert Coin, Pieces of Eight, Simulation Vault, Frontiers
of Today) each meta-link to One Coin; One Coin points to nothing. There is no
pretend-money step: the first test is one real purchase (about 2 ILS fee if
refunded), and payment opens to the public now. One Coin's page lists what is
inside each paid course today and ends "כל מה שיתווסף בעתיד כלול ✨".
Why: Nir wants the real thing today; the sandbox only delays. D129, D130, D131,
D132. Moodle refuses circular meta links.
How it now stands: 8.4 and 8.8 are read with this block and D127. The old "Insert
Coin is the payment door" is replaced by One Coin. Wrong wording: "Insert Coin
costs 5 US dollars... ONE payment in Insert Coin unlocks all four."
===============================================================================
CORRECTION FROM NIR -- END
===============================================================================
8.8 PAYPAL
--------------------------------------------------------------------------------

1. ONE PAYMENT. The price buys access for ever (D54).
2. OWNER ACTS: in PayPal's pages for developers, Nir makes an
   "app" and gets two keys. He types them into Moodle's payment
   page himself.
3. The script adds "Enrolment on payment" to Insert Coin, with
   the price and the currency from the configuration. Access has no
   end date.
4. PRETEND MONEY FIRST. PayPal has a test mode. Then ONE real
   purchase by Nir, from a second account, and its refund.
5. A REFUND is given by Nir, in PayPal. Then the agent ends
   that account's access in Moodle. Neither happens by itself.
6. PayPal sends the receipt. Moodle keeps only who, when and
   how much.

--------------------------------------------------------------------------------
8.9 THE BUILDER, AND NIR'S UPLOAD
--------------------------------------------------------------------------------

"am moodle sync" makes Moodle match the files.

1. THE HANDS. Small PHP programs in line/moodle/ . Each does
   one thing, through Moodle's own functions: the same ones
   that Moodle's screens use. They never write into the
   database, and never copy files into Moodle's folders.
2. THE MARK. Everything the script makes carries an ID number
   that begins with "am-". The script touches only marked
   things. It never deletes: a retired Level is hidden, and its
   scores stay.
3. SAME TWICE. A second run changes nothing. With the word
   "dry", it only says what it would change.
4. IT BUILDS: the front page, the menu, the site pages, the
   departments and their sections, the film players, Insert
   Coin with its price, and the short links.
5. It runs on the serving PC only.

NIR'S UPLOAD, for one Level. This is step 16 of the line.
1. Sign in as admin. Open the department. Switch edit mode on.
2. Drag the Guide file from the packages folder onto the
   Level's section. Choose "Add a SCORM package".
3. Open Insert Coin. Drag the Challenge file onto the
   department's section. The same choice.
4. Say "uploaded".
Then the sync runs: at once if an agent is there, and otherwise within
ten minutes by itself (Part 09, D57). It knows each package by its
fingerprint, which must be that of the newest build. It gives
the package its public name, its place and its mark. The
Level's state becomes "live". Its short link is made. Last, the
Level's page is fetched as a guest.

A CORRECTION. Open the package's settings, drop the new file
over the old one, save, and say "uploaded". The packer keeps
the manifest's identifiers the same from build to build, so
that the scores stay.

LATER. If the uploads become a burden, the EXPERT can write one
more hand, which adds a package through Moodle's own functions.
Nir decides.

--------------------------------------------------------------------------------
8.10 FIRST THINGS TO TRY
--------------------------------------------------------------------------------

With the golden Level. On a phone, on mobile data, in a private
window.

T1. A guest opens the front page, a department, the Level, and
    turns the Guide's pages. No sign-in is asked.
    IF MOODLE REFUSES GUESTS: the Guide is also put under
    /am/guide/NAME/ as plain files, and the Level's page shows
    it in a frame. The package works without Moodle (Part 05,
    5.11).
T2. A new account without payment sees the price and the pay
    button, and cannot open a Challenge.
T3. A payment with pretend money opens the Challenges. A score
    of 6 of 8 arrives, and stands on the Grades page.
T4. A second account cannot see the first.
T5. The confirmation mail and the password mail arrive at two
    different mail providers, and not in the spam folder.
T6. A package is replaced by a new build. The old score is
    still there.
T7. Websites OFF, then ON at the other PC (Part 09). Everything
    above still holds.

"am moodle try" runs T1, T2, T4 and T6 by itself. T3, T5 and T7
need Nir, once.

--------------------------------------------------------------------------------
8.11 COMMANDS, ROLES, DONE
--------------------------------------------------------------------------------

COMMANDS, added to "am":
1. am moodle sync -- with the word "dry": only says.
2. am moodle try

WHO DOES WHAT.
1. THE STRONGEST MODEL, ONCE (read Part 11, 11.7): the installation; the hands; the
   settings of 8.5 and 8.6.
2. THE WORKHORSE: runs the sync and the tests.
3. NIR, OWNER ACTS, each from a checklist written on the day:
   O4. The admin password.
   O5. The mail service and its records.
   O6. The PayPal keys.
   O7. The challenge on the sign-up page, at Cloudflare.
   And for each Level, the upload.

DONE MEANS.
1. www.strulovitz.org opens in Moodle, and the old site answers
   at pre.strulovitz.org (Switch Day, Part 01).
2. T1 to T7 hold.
3. The golden Level is live, and its short link works.
4. A second run of the sync changes nothing.

WORDS ADDED TO THE GLOSSARY.
1. DEPARTMENT (in Moodle) -- one free course.
2. INSERT COIN -- the one paid course, with all Challenges.
3. SITE PAGE -- a page of the site, made from a file in Git.
4. STUDIO WORDS -- the few Moodle words that are renamed.
5. THE HANDS -- the small programs that work inside Moodle.
6. THE MARK -- the ID number "am-" on everything the script
   made.
7. SYNC -- making Moodle match the files.

================================================================================
END OF PART 08
================================================================================
