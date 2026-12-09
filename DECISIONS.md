NIR'S DECISIONS
===============

WHAT THIS FILE IS

The Bible (bible/part-00.md through part-13.md) is the law. Bible LAW 10 says
that when the code and the Bible disagree, the Bible wins, and that no agent
may silently "fix" the Bible. So when Nir makes a ruling that differs from
something the Bible says, the ruling is recorded HERE, dated, in plain words,
and the Bible text itself is left exactly as written.

Every agent working on this project reads this file together with Part 00.


DECISION 1 - THE REPOSITORY AND THE WEBSITE ARE ONE
Date: 2026-08-21
Decided by: Nir
Ruling: This repository keeps its name, strulovitz-website. It is not renamed
and no separate repository is created.

Nir's reasoning, in his own words: "ai-panorama" is the name of the MAGAZINE,
not the name of a repository. He does not have a separate website. This IS his
website, and it is now turning into this magazine. The site also carries links
to his other projects: the ones that live as pages on this same domain (the
Hive and the Ghost), and the ones that live on other domains (PeakTogether and
Learnime).

Which Bible text this touches: bible/part-01.md section 1.7 opens with the
words "One Git repository, named ai-panorama". Read that sentence as "one Git
repository, which is strulovitz-website". Everything else in section 1.7 - the
folder layout, the mirroring to the laptop, the GitHub-is-backup-only rule -
stands unchanged and is being followed exactly.

What this means in practice:
1. The magazine's machinery (bible, pipeline, site, comfy, exports, ops,
   schemas, config) lives in folders inside this existing repository.
2. The existing pages (index.html, hive/, ghost/, images/, style.css) are not
   touched, not moved, and not broken by any of this work.
3. strulovitz.org remains one website, whose front door leads both to the
   magazine and to Nir's other projects.


DECISION 2 - WHICH AI MODEL DOES WHICH WORK
Date: 2026-08-21
Decided by: Nir
Ruling: Expensive models are for hard and important work only. Simple work
goes to a cheaper model to save money.

How this is arranged: a helper agent called "grunt" is configured at
/home/nir/.config/opencode/agent/grunt.md and runs on Claude Sonnet 5. Its
instructions carry the parts of the Bible it is most likely to break by
accident. Claude Opus 5 keeps the design work: the four-dimensional
mathematics, the layout and projection code, the database model, the security
wrapping, prompt design, and anything touching an Iron Law.

This decision is not a compromise. Bible part-12.md section 12.5.3 already
demands it as the project's economics: a cheaper model that passes the quality
gate has earned the job.


DECISION 3 - EVERYTHING BIG LIVES ON THE HOME PARTITION
Date: 2026-08-21
Decided by: Nir
Ruling: Large and growing things go on the big disk.

The facts on Atlas, the desktop: the system partition has about 92 GB in total
with roughly 46 GB free. The /home partition has 1.7 TB with roughly 1.2 TB
free. There is also an external 3.6 TB drive that is 88 percent full and
formatted for Windows, which makes it unsuitable for the database.

Therefore every data folder that grows - the Neo4j database, the frozen source
text and transcripts, generated images, build exports, caches, model files -
is placed under /home/nir/ and never left at a package's default location
under /var. This is written into every runbook and into the grunt agent's
standing instructions, because installers will quietly try to do the wrong
thing.


HOW TO ADD TO THIS FILE

Append a new numbered decision. Never edit or delete an existing one; if Nir
changes his mind, add a new decision that says so and names the one it
replaces. Same discipline as the archive itself: history is added to, never
rewritten.


DECISION 4 - THE OLD SPARE COMPUTER IS NOT PART OF THIS PROJECT
Date: 2026-08-21
Decided by: Nir
Ruling: Nothing is to depend on the old spare computer, at all.

Nir's reasoning, in his own words: it is very old, he expects it to just stop
working soon, and he does not want to leave it on day and night. He does not
want to rely on it for anything.

An earlier suggestion to move the weekly price snapshot onto it, so that the
archive would not depend on the desktop being switched on, is WITHDRAWN. The
machine gets no name, no Telegram bot, and no job.

Why this costs us nothing: the weekly snapshot timer on Atlas is set with
catch-up turned on, so if the desktop was switched off on Monday the snapshot
runs as soon as it is next switched on. No week is lost, and no second machine
is needed to guarantee that.

Standing instruction to every future agent: do not propose using that
computer, and do not propose leaving any machine running day and night. Both
ideas were considered and ruled out here.


DECISION 5 - FOUR MACHINE NAMES, FOUR TELEGRAM BOTS
Date: 2026-08-21
Decided by: Nir
Ruling: The names are approved. Four bots, one for each operating system Nir
actually works in:

1. Atlas - Desktop Linux    @AtlasDesktopBot   (Linux Mint 22, the magazine's
                                                control room)
2. Forge - Laptop Linux     @ForgeLaptopBot    (Debian 13, the graphics card)
3. Atlas - Desktop Windows  @AtlasWindowsBot   (Windows 11 on the desktop)
4. Forge - Laptop Windows   @ForgeWindowsBot   (Windows 11 on the laptop)

Plus one separate PUBLIC read-only channel for readers, which is not a bot:
suggested @AIPanorama .

The name Beacon, proposed for the old spare computer, is dropped along with
the machine itself. See decision 4.

Why one bot per computer rather than one shared bot: a Telegram token can only
be listened to by one program at a time, so two machines sharing a token would
steal each other's messages. Full explanation and the two-minute creation
steps are in ops/TELEGRAM-BOTS.md .


DECISION 6 - THE REAL BOT USERNAMES (correcting decision 5's placeholders)
Date: 2026-08-21
Decided by: reality, accepted by Nir
Ruling: The plain usernames wanted in decision 5 were already taken by
strangers on Telegram, because a bot username must be unique across the whole
world. The real usernames therefore carry Nir's name in front, which also makes
them recognisably his. The DISPLAY NAMES stay the short friendly ones.

1. Atlas - Desktop Linux   display name "Atlas Desktop"   @NirAtlasDesktop_bot
   Created 2026-08-21, token stored in .env on Atlas, description set, live.
2. Forge - Laptop Linux    display name "Forge Laptop"    @NirForgeLaptop_bot
   Not created yet. Its token belongs in the .env on FORGE, not on Atlas.
3. Atlas - Desktop Windows display name "Atlas Windows"   @NirAtlasWindows_bot
   Not created yet.
4. Forge - Laptop Windows  display name "Forge Windows"   @NirForgeWindows_bot
   Not created yet.

Rule for whoever creates the remaining three: if a username is taken, append
digits (for example @NirForgeLaptop26_bot) and record the real one here. The
display name is set by the agent afterwards with the setMyName call, never by
asking Nir to type it, because that is exactly how the first bot ended up named
"@AtlasDesktopBot" with a stray @ sign.


DECISION 7 - PLAIN MACHINE NAMES. "ATLAS" AND "FORGE" ARE ABOLISHED
Date: 2026-08-21
Decided by: Nir
Ruling: The machines are named after what they plainly are. The poetic names
Atlas and Forge are dropped everywhere: in Telegram, in Tailscale, in the
runbooks, in the code comments, and in every message written to Nir.

Nir's reasoning, in his own words: "for me the atlas shit and forge shit is
meaningless. i only understand things like desktop and laptop, linux and
windows."

THE FOUR NAMES, AND THEY ARE THE SAME IN EVERY PLACE:
1. desktop-linux    the Linux Mint side of the desktop computer. The library
                    and the factory: Neo4j, the pipeline, the price archive.
2. desktop-windows  the Windows 11 side of the same desktop computer.
3. laptop-linux     the Debian side of the laptop. The graphics card work:
                    images through ComfyUI, speech-to-text through Whisper.
4. laptop-windows   the Windows 11 side of the same laptop.

Already applied on 2026-08-21: the Tailscale name of this computer, and the
Telegram bot's display name, are both now "desktop-linux" / "Desktop Linux".

WHAT CANNOT BE CHANGED, AND WHY IT DOES NOT MATTER: a Telegram bot's ADDRESS
is permanent once created, so the first bot keeps the address
@NirAtlasDesktop_bot even though it now displays as "Desktop Linux". Nir sees
the display name in every message; the address only appears when adding the
bot. If he ever wants the address to match too, the fix is to create a fresh
bot (for example @NirDesktopLinux_bot), paste its token, and abandon the old
one. His choice, not an agent's.

Which Bible text this touches: bible/part-01.md section 1.2 names the machines
ATLAS and FORGE, and later Parts use those words. The Bible text is NOT edited
(LAW 10). Read every "Atlas" in the Bible as "desktop-linux" and every "Forge"
as "laptop-linux".

STANDING INSTRUCTION TO EVERY AGENT: never invent a nickname, a codename, or a
metaphor for a machine, a script, or a folder that Nir has to learn. Name
things after what they plainly are. Nir does not read code and did not ask for
poetry; he asked for a magazine.


DECISION 8 - THE BOTS WERE REBUILT WITH PLAIN ADDRESSES
Date: 2026-08-21
Decided by: Nir
Ruling: All bots created earlier that day were deleted and are being rebuilt so
that the ADDRESS matches the plain machine name too, not only the display name.
Decision 6's usernames are therefore history; these are the real ones.

1. Desktop Linux    @NirDesktopLinux_bot     created 2026-08-21, live, its
                                             token is in .env on desktop-linux.
2. Laptop Linux     @NirLaptopLinux_bot      not created yet. Its token belongs
                                             in the .env on the LAPTOP only.
3. Desktop Windows  @NirDesktopWindows_bot   not created yet.
4. Laptop Windows   @NirLaptopWindows_bot    not created yet.

How this happened, recorded honestly because the lesson matters more than the
tidiness: an agent explained how to delete the old bot and put the words "make
the new one FIRST, then delete the old one" at the BOTTOM of the message. Nir
acts immediately and in the order written, so he deleted every bot he had. See
the communication rules at the top of SESSION-STATE-AI-PANORAMA.md, rule 4:
the important thing goes FIRST. This decision exists partly as a monument to
that rule.

WHO MAY COMMAND THIS COMPUTER: only Nir's numeric Telegram id, and nothing
else, ever (bible/part-07.md 7.8.1). Not a username, which can be given up and
claimed by a stranger; not a display name, which can be copied exactly. The
check lives in one function, is_owner() in pipeline/lib/telegram.py, and every
future listening ear must call it. A stranger gets SILENCE, never a refusal,
because a refusal advertises that something worth attacking is here.
As of 2026-08-21 nothing listens for incoming messages at all, so no one can
command the computer over Telegram - not even Nir. That ear arrives with
OpenClaw, and the guard is already waiting for it.


DECISION 9 - NO ARCHAEOLOGY. A PRICE LIST IS NOT A LEADERBOARD
Date: 2026-08-21
Decided by: Nir, after catching an agent publishing nonsense
Ruling: The magazine never presents a raw maximum, minimum or ranking taken
straight from a seller's catalogue. Every comparison must first be reduced to
what a reader could sensibly use TODAY.

What happened, recorded honestly because the lesson is the valuable part: an
agent asked the fresh price archive for "the most expensive models" and "the
biggest context windows" and repeated the answers to Nir as if they were news.
Nir immediately spotted that they were museum pieces and asked: "are you
building an archeology magazine for AI?" He was right. The data itself was
genuine and current - it contained Claude Fable at 10 dollars in and 50 out,
GPT-5.6 Sol Pro at 2.50 and 15, Grok 4.6, and Kimi K3 with a million-token
context, all correct. The QUESTION was defective, not the archive.

What the catalogue of 419 listings actually contained:
1. Five entries that are not models at all but ROUTERS which forward a request
   to whichever model they choose. Two of them advertise a two-million-token
   context that belongs to nothing you can point at.
2. Sixty-one "(batch)" entries, which are the same model at half price for
   slow work. They are a discount, not a model, and they double-count every
   family they appear in.
3. Fifty-four listings first published in 2024 or earlier, still purchasable,
   including o1-pro at 600 dollars per million words out - by far the most
   expensive number in the file, and completely irrelevant to a reader.
4. Superseded generations still on sale next to their successors, for example
   Grok 4.20 sitting beside Grok 4.6 while advertising a bigger context than
   the newer model. A date filter alone does not catch this; only knowing
   which listing is the current member of its family does.

THE RULES THAT FOLLOW, AND THEY APPLY TO EVERY COMPARISON THE SITE EVER SHOWS:
1. Routers, aliases and "auto" entries are never ranked against models. They
   are a separate kind of thing and get their own label.
2. Batch and discount variants never appear as separate competitors. They may
   appear as a second price attached to their own model.
3. Superseded models are shown as HISTORY, in the price-history view where they
   are genuinely interesting, and never in a "biggest" or "most expensive"
   list.
4. Every leaderboard states in plain words which listings it excluded and why.
   A number without its exclusions is not honest.
5. Nothing derived is ever written back over the archive. The archive keeps
   every listing forever, including the museum pieces: they are needed for the
   price-history dataset and they cost nothing to keep. The filtering happens
   when a question is asked, not when data is stored (LAW 12).

Which Bible text this reinforces: part-00.md ADVANTAGE 2, which already says
that one-dimensional benchmark reporting "hides the truths that matter", and
part-08.md, which separates IMPORTANCE from PROMINENCE. This decision is that
principle applied to the seller's catalogue, which is the first real data the
project ever touched.

STANDING INSTRUCTION: no agent may show Nir, or the public, a figure taken
straight from a source's list. State what was excluded, or do not publish the
figure.


DECISION 10 - ADVERTISING AND AFFILIATE LINKS ARE ALLOWED
Date: 2026-08-21
Decided by: Nir
Ruling: Advertising and affiliate links are allowed. Nir marks them clearly and
points them out honestly. The footer line about licences and "no advertising,
ever" is deleted from the site, with no replacement.

Nir's reasoning: "how do you say in the next line that this is to take care of
my girlfriend's future if you take away the main way of making money from this
project?"

This overrides part-00.md LAW 9's forbidden-income list. Two things from LAW 9
still stand, because they are what keeps the money coming: say plainly where a
link pays us, and never let money move a ranking or a benchmark number.

Agents: never add licence text or "no advertising" boasts to a page, and do not
add advertising either until Nir says so.


DECISION 11 - NIGHT WATCH COMES AFTER THE MAGAZINE
Date: 2026-08-21
Decided by: Nir
Ruling: The magazine itself gets built first. Night Watch comes afterwards.
NIGHT-WATCH.md stays as the written design and is not acted on. Its menu entry
and page stay, tagged "planned" rather than "soon", because nobody has promised
a date. No agent proposes starting it; Nir will say when.


DECISION 12 - AN EDITION IS ONE MODEL DOING EVERY SINGLE ROLE
Date: 2026-08-21
Decided by: Nir
Ruling: An edition of the magazine is made COMPLETELY by one model. That one
model does every role: it extracts the facts from the sources, it writes the
headline, the TLDR, the prose and the ELI5, it chooses the tags, it checks its
own work, AND it writes the prompts for the illustrations. Then the next
edition's model does the identical job on the identical raw material.

There is NEVER a situation where model A extracts, model B writes and model C
verifies. Nir's words: "NO !!! the situation is like this: if for example we are
doing the edition model (A) : then model A is ALL OF THE ROLES."

THE IMAGES ARE NOT AN AFTERTHOUGHT. Nir: "making all the prompts for the images
which i am not sure why you neglect this part this is very important to me the
images." The image prompt is part of the editorial craft being compared, so it
is written by the edition's own model, never by a shared helper model.

Which Bible text this overrides:
1. part-06.md 6.11.2, "model routing by task value" - extraction and
   verification to mid-tier models, synthesis to the best model. Dead. One
   model per edition does all of it.
2. part-10.md 10.3.1, the config-pinned verifier that "is never one of the
   contestants - the referee does not play". Dead. Each edition model checks
   its own work.
3. part-06.md 6.3.1's `extract_model` and 6.7.2's `verify_model` as separate
   configuration values. There is ONE model name per edition run.

What still stands, unchanged and load-bearing: every DETERMINISTIC check in
part-06.md 6.7.1 and 6.7.3, which is CODE and not a model. Every number, date
and name in the prose must exist in the extracted facts; every quoted span must
match the frozen source character for character; every proper noun must resolve
to a known entity. A model marking its own homework therefore cannot slip a
wrong number past us, because the thing that catches wrong numbers was never a
model in the first place.


DECISION 13 - THE EDITION ROSTER, AND WHAT IS DELIBERATELY EXCLUDED
Date: 2026-08-21
Decided by: Nir
Ruling: The roster is the MIDDLE of the spectrum: models too big for anybody to
run at home, but not the frontier flagships. One model per company, to keep the
work manageable. Nir chose each one by name.

  openai/gpt-5.6-terra      THE DEFAULT the site opens with
  anthropic/claude-sonnet-5
  google/gemini-3.7-flash
  x-ai/grok-4.6
  deepseek/deepseek-v4-pro-0813
  z-ai/glm-5.3
  qwen/qwen3.8-max
  moonshotai/<pending>      see the note below

WHY THE DEFAULT IS GPT. Nir: "people identify AI with GPT (those who do not
know the field)."

HIS REASONS, MODEL BY MODEL. Terra because it is OpenAI's MIDDLE tier of the
current 5.6 generation - Sol is the big one, Luna is the small one - and because
naming an older generation like 5.4 when 5.6 exists is not acceptable. Sonnet 5
from Anthropic because Opus 5 (the agent writing this) and Fable are expensive.
GLM 5.3 rather than 5.2 because of all the post-training it received. Qwen 3.8
Max because it is still a reasonable price and more interesting than the
smaller Qwens. Gemini 3.7 Flash because it is at least relatively new - Nir on
Google: "this whole company i hate them so much". Grok 4.6 from xAI. DeepSeek
V4 Pro 0813 because it is cheap enough to include.

THE KIMI SLOT IS OPEN. Nir asked for Kimi K2.7 because K3 is frontier-priced.
Checked live against OpenRouter on 2026-08-21: a general-purpose K2.7 does not
exist. Only moonshotai/kimi-k2.7-code is sold, a coding-tuned variant. The
newest general Moonshot model below K3 is moonshotai/kimi-k2.6. Nir decides
which; no agent fills this in by guessing.

DELIBERATELY EXCLUDED, AND WHY:
1. FREE MODELS. Nir: "i do not want things that are free and later disappear."
2. ANYTHING SMALL ENOUGH TO RUN AT HOME - Mistral Small and its kind. If a
   local-model edition ever happens it is its own clearly-separate thing.
3. Rejected by name: inclusionai/ling-2.6-1t, tencent/hy3, meituan/longcat-2.0,
   the bytedance seed models, nvidia/nemotron ("not strong at all"), and
   anthropic/claude-haiku-4.5 ("who use this? nobody").
4. THE FRONTIER FLAGSHIPS: Kimi K3, GPT-5.6 Sol, Opus-class models. Too
   expensive to run a whole magazine through.

Which Bible text this touches: part-10.md 10.1.4's roster sketch. Replaced by
the list above. part-10.md 10.2's CONTROL EDITION generated by code is not
part of this decision either way and has not been discussed.


DECISION 14 - WE INVENT NO BENCHMARK. WE PLOT THE WORLD'S BENCHMARKS IN 3-D AND 4-D
Date: 2026-08-21
Decided by: Nir
Ruling: AI PANORAMA does not create benchmark scores of its own. It takes the
benchmarks that already exist and are already published - GDPval, SWE-bench and
the rest - and does the thing nobody else does with them: lets a reader COMBINE
several of them into three-dimensional and four-dimensional graphs, instead of
the one-dimensional bar chart everybody else prints.

Nir's words: "we are not making new benchmarks in this website, we are using
EXISTING benchmarks where the models are already rated like for example GDP Val
or SWE-bench etc. we are just making instead of 1 dimension graphs (which almost
everybody display) we allow to combine into 3-D and 4-D graphs."

Which Bible text this overrides: part-10.md 10.4, THE FAITHFULNESS SCOREBOARD,
in its entirety as a published product - the entailment rate, the invented
per-edition scores, the referee model that computes them, and the arena of
10.7. None of that is built. There is no referee model, because there is no
score of ours for a referee to award.

WHAT THE EDITIONS ARE FOR, THEN: so a reader can READ each model's actual work
on the same raw material and judge it with their own eyes. That is the honest
comparison. The mechanical code checks of part-06.md 6.7.1 remain, but they are
QUALITY CONTROL for publishing, not a scoreboard for the public.

Also unchanged and still true: the standing instruction under DECISION 9 - no
agent shows Nir or the public a figure taken straight from a source's list. A
borrowed benchmark number is published with its source, its date, and what it
does and does not measure.


DECISION 15 - THERE IS NO DAILY DOLLAR CEILING. THE ROSTER IS THE LIMIT
Date: 2026-08-21
Decided by: Nir
Ruling: The spending control is the CHOICE OF MODEL, not a dollar valve that
halts a run half way through. Nir: "i do NOT want this ceiling of 5 dollars. we
will do NOT the most expensive models , this is our limit. if this is expensive
we will do the magazine less frequently. this is our limit."

So: no per-day hard stop, no pause-and-ask on a budget line. If an issue costs
more than expected, the answer is fewer issues per year, decided by Nir, not a
machine stopping in the middle of a sentence.

Which Bible text this overrides: part-07.md 7.5.1's four-layer spend cap, and
part-06.md 6.11.1's per-day cap and pause-and-ask. The OPENROUTER_DAILY_BUDGET_USD
line in .env is retired.

WHAT REPLACES IT, AND WHY IT IS NOT NOTHING:
1. EVERY CENT IS STILL RECORDED, per call, per stage, per story, per edition, in
   the job ledger. Cost per edition is a number Nir sees.
2. Per-call output-length ceilings stay, because they stop a runaway loop from
   printing a million tokens, which is a bug guard and not a budget.
3. The account-level limit on OpenRouter's own website stays available as the
   backstop that survives our own bugs. Nir sets it or does not, on their site.
4. An estimate is shown BEFORE an expensive run, so the decision is his and is
   made in advance instead of by an interruption.


DECISION 16 - A MODEL'S MISTAKES ARE THE PRODUCT. NOTHING IS GATED, NOTHING IS HIDDEN
Date: 2026-08-21
Decided by: Nir
Ruling: There is NO verification gate. Whatever an edition's model writes is
published as that model's edition, mistakes included. We do not block it, we do
not repair it, we do not quietly improve it, and we do not annotate it as wrong.

Nir's words, which are the whole design in one paragraph: "if a model writes
bullshit then the reader will raise his/her eyebrow and say to him/herself 'this
doesn't sound right', let me check what is the take of another AI model about
this article/explanation, like ANOTHER edition, which is just choosing from a
listbox, instantly he/she see that this hallucinating model cannot be trusted.
this is GOOD. it is NOT a failure of our website. it is the PURPOSE of our
website."

He also rejected the premise of the machinery itself: no code can judge whether
a rephrasing carries the same meaning. "i do not know of any 'code' except
intelligent AI that can analyze text and decide if this is the same meaning in
different phrasing... i think summarization requires the highest intelligence."
And he refused the idea even if it worked: "even if you had such magic code, i
do not want it."

Which Bible text this overrides:
1. part-06.md 6.7 in its entirety, "VERIFY: THE GATE BEFORE ANYTHING IS
   PUBLISHABLE" - all three layers, the deterministic checks, the entailment
   checks, the hallucinated-entity sweep, and the repair loops. Deleted as a
   gate. Nothing sends a story back to be rewritten.
2. part-06.md 6.3.3's auto-rejection of claims whose spans do not match.
3. part-06.md 6.10's golden set and nightly canary AS QUALITY CONTROL OF
   CONTENT. Whether some form of "is the machinery still running" canary is
   wanted has not been decided and is a separate question.

WHAT AN AGENT MUST THEREFORE NEVER DO: never edit a model's output; never pick
the best of several attempts; never retry because the answer looked poor; never
add a warning label to a model's article. Retrying is allowed ONLY when no
answer arrived at all - a network failure, a refusal, an empty response - and
every retry is recorded in the ledger with its reason.

WHAT STILL STANDS: the frozen original sources are still kept, because the
reader must be able to click through to what the story was built from, and
because an honest comparison needs the raw material to be identical for every
model. Freezing sources is EVIDENCE, not verification.


DECISION 17 - IT IS A CONTINUOUS STREAM, NOT MONTHLY ISSUES. IT IS SHAPED LIKE WIKIPEDIA
Date: 2026-08-21
Decided by: Nir
Ruling: There are no issues. There is no "this month's edition". A story is
added when Nir decides something interesting happened - "maybe 1 story, maybe a
few stories, maybe no stories at all, depending on whether something important
happened, and how busy i was".

In what sense it is still a magazine, in his words: "this is like Wikipedia. it
is a magazine in a sense that it tries to tell not about everything, only about
what is the most interesting subjectively to my audience which i hope are
similar to me in spirit, so that i can target correctly to their collective
taste."

Which Bible text this overrides: part-10.md 10.1.1's definition of an edition
as "one model's complete editorial rendering of ONE ISSUE's story set", and the
monthly issue cycle of part-11.md. An edition is a MODEL, standing permanently,
and it renders every story that exists. Editions are not dated bundles.

Practical consequence, and it is the point of DECISION 18's grid: because there
are no issues, work arrives one story at a time and one model at a time, so the
machinery must always be able to answer the question "which cells of the grid
are still empty?" and fill exactly those.


DECISION 18 - THE GRID, AND THE THREE SEPARATE PARTS OF THE SITE
Date: 2026-08-21
Decided by: Nir
Ruling on the grid: everything is a matrix. Stories down the side, the eight
roster models across the top. Every cell is one model's rendering of one story.
Adding a model adds a column, and the machine fills that column for every story
that already exists. Adding a story adds a row, and all eight models fill it.
Both are the same command; it does only what is MISSING and is always safe to
re-run. Nir's requirement in his own words: "tomorrow we add a new model AI, and
we want to make with him all the stories... or tomorrow we add one more article
and we need to ask ALL the AI models to produce the necessary things for this
article, like ELI5 and TLDR and images etc. this needs to be easy... please plan
everything in a modular fashion that we can always add."

Ruling on the site's parts: the grid describes THE ARTICLES ONLY. It does not
describe the combined higher-dimension benchmark graphs, which are their own
part of the site (DECISION 14), and it has nothing to do with Night Watch,
which is a future project (DECISION 11).

Ruling on symmetry: every model's folder is identical in shape and rank. GPT
gets no privileged position in the structure. What the home page links to is
decided by ONE setting naming the default model, currently gpt-5.6-terra, so
changing the site's default face is a one-word edit and not a re-organisation.


DECISION 19 - MOONSHOT IS K2.6, AND EVERYTHING RUNS IN BATCH
Date: 2026-08-21
Decided by: Nir
Ruling: the Moonshot slot in the roster is moonshotai/kimi-k2.6, the general
model, NOT kimi-k2.7-code which is coding-only. Nir: "you were right and i were
wrong, please use K 2.6."

Ruling: every edition run uses the BATCH form of each model - the identical
model and weights at half the price, in exchange for no promise of a fast
answer. Nir: "please do everything you can in batch. we have time." Where a
model has no batch form, the instant form is used and that fact is recorded.

Consequence for the ledger: a batch job's cost and its waiting time are both
recorded, so the true cost of an article across all eight models is a real
measured number rather than an estimate.


DECISION 20 - EIGHT EDITIONS MEANS EIGHT GALAXIES, STORED SEPARATELY
Date: 2026-08-21
Decided by: Nir
Ruling: each edition has its OWN map. Not one shared map with different words
on it - eight genuinely different four-dimensional worlds, because each model
chooses its own tags and its own links, and those choices are what decide where
a node sits and what it sits next to. Switching edition rearranges the sky.

Nir's reasoning, which also disposes of the objection that readers must learn
the map: "nobody is learning our map, in the same way that nobody is memorizing
the location of wikipedia pages. people read and click on the links and get from
one to the other. if one editor in Wikipedia is dumb, and make dumb links, then
this is also a test of intelligence that we want."

So the LINKS ARE CONTENT, exactly like the prose and the pictures. A model that
connects unrelated things, or fails to connect obviously related things, is
showing the reader something true about itself. That is the product (DECISION
16).

Storage requirement, in his words: "please make it in the database that it
stores each galaxy separately, i am sure that it is possible, just like you can
do different tables in a normal database."

Which Bible text this overrides: part-10.md 10.1.2, which states that "the
graph, the positions... are IDENTICAL across editions" and that "editions vary
exactly one thing: the editorial craft". Dead. The graph and the positions vary
too, because choosing what relates to what IS editorial craft.

Consequences an agent must respect:
1. Every position, every tag, every link belongs to exactly one edition and is
   stored under it. Nothing is shared between editions except the FROZEN
   SOURCES, which are identical for everybody by design (that is what makes the
   comparison fair).
2. The layout is computed once per edition, so eight layouts, each deterministic
   under its own recorded seed.
3. part-03.md's no-jumping rule (Procrustes alignment between epochs) still
   applies WITHIN an edition over time, so one model's own galaxy does not
   secretly become a different galaxy. It does NOT apply between editions:
   they are supposed to differ.


DECISION 21 - EVERY EDITION MUST CARRY AN ILLUSTRATION PROMPT. A MISSING FIELD IS NOT AN OPINION
Date: 2026-08-22
Decided by: Nir
Ruling: every model must produce a prompt for its own illustration, for every
story, without exception. If a model leaves it out, it is asked again - handed
back its OWN finished article and asked only for the picture. Nir's words: "i
want each one to make a prompt for an image!!! give these models the output that
they gave (text) and ask for an image prompt and save it."

WHAT THIS CORRECTS, AND IT WAS MY MISTAKE, NOT HIS: Claude Sonnet 5 finished two
editions without an image prompt, and I recorded that as a fact about Sonnet and
left it, citing DECISION 16. That was wrong, and Nir was right to be angry. It
also came wrapped in jargon - I answered him with the words "ruling 16", a
number from a file, instead of plain English. Do not do that to him.

THE DISTINCTION THAT DECISION 16 ACTUALLY DRAWS, now stated properly:
1. A model's JUDGEMENTS are never touched. A weak article, a dull headline, a
   silly link, a wrong number: published exactly as written, forever. That is
   the product, and the reader comparing editions is the fact-checking.
2. A model's ABSENCE of work is not a judgement, it is an unfinished job. A
   required field left empty is asked for again. The pictures are half of what a
   reader compares, so an edition without one is not an opinion about
   illustration - it is simply missing.

HOW IT IS DONE, so it stays fair: the model receives its own headline, its own
summary and its own article, and one instruction asking for the illustration
paragraph. It never sees another model's work, never gets a hint, and nothing it
wrote earlier is altered by a single character. The rendering records
image_prompt_asked_separately so the record is honest about which prompts were
written in the second pass.

THE COMMAND, which is general and not a one-off patch:
    cd pipeline && uv run stages/render_edition.py --all --all-models --fill-image-prompts
It touches only editions whose prompt is empty, and costs a fraction of a cent
each. Two were filled on 2026-08-22 for $0.0091 in total, bringing all forty
editions to forty illustration prompts.

ALSO A STANDING INSTRUCTION ABOUT LANGUAGE: never answer Nir with a rule number.
He does not read code and he does not memorise our filing system. Say what the
rule IS, in a sentence, in ordinary words.


DECISION 21b - ANOTHER CHANCE IS NOT A FIX
Date: 2026-08-22
Decided by: Nir
Ruling: when a model's answer arrives spoiled by something that is not a
judgement - in this case an illustration prompt that began with the model's own
thinking-out-loud sentence, "This is going to require some thought." - we ask it
again rather than edit it. Nir's words: "ask him again, option A, we are not
fixing, but we will give it another chance."

What that means precisely, and the difference matters:
1. We do NOT edit the words. Not to trim a stray sentence, not to tidy anything.
2. We do NOT keep the better of two answers. The new answer REPLACES the old one
   whatever it looks like, which is why this is a second chance and not a
   selection process. Keeping the nicer of two attempts would be us doing the
   editing while pretending the model did it.
3. The cache is bypassed on a second chance, or the identical answer would
   simply be handed back.
4. The rendering records image_prompt_second_chance, so the record stays honest
   about which paragraphs were the model's first attempt and which its second.

The command, which is general:
    uv run stages/render_edition.py --story <slug> --model <id> \
        --fill-image-prompts --again

Outcome on 2026-08-22: Claude Sonnet 5 used its second chance well and wrote a
clean paragraph with no preamble, for $0.0045. A check across all forty editions
then found no other prompt whose opening sentence was the model talking rather
than describing a picture.


DECISION 22 - WHERE A PICTURE APPEARS. THERE IS NO GALLERY
Date: 2026-08-22
Decided by: Nir
Ruling: every illustration appears in exactly two places, and nowhere else:

1. FULL SIZE, at the very beginning of its own article - the plain explanation,
   which IS the article (there is no separate simple version) - shown when the
   reader CLICKS the node.
2. AS A SMALL THUMBNAIL, inside that same node's hover card, beside the one-line
   TLDR, shown when the reader HOVERS over the node.

Nir's words: "they are NOT turning into one page, they are embedded each inside
its own article (in the beginning of the ELI5 which appear when the user clicks)
in full size; and they are embedded each in its own TLDR (which appears when the
user hovers) in small thumbnail."

THERE IS NO GALLERY, no "the pictures" page, no grid of illustrations to browse,
and no page comparing the eight editions' images side by side. A picture is part
of the story it belongs to. The comparison between editions happens the way every
other comparison on this site happens: the reader switches edition and sees a
different picture at the top of the article, in place.

WHERE THE FILE LIVES ON DISK: in the same folder as the words it accompanies,
which Nir also asked for explicitly - "of course the picture is saved in a folder
along with what is the texts that this picture is accompanying". So:
    content/stories/<story>/editions/<company--model>/images/
next to that edition's own rendering.json, article.md and image-prompt.txt.
Nothing about a picture is stored anywhere else, so a story folder is always
self-contained and can be read, moved or archived whole.

TWO CONSEQUENCES FOR WHOEVER BUILDS THIS:
1. The hover card in site/src/vr/main.js currently shows the headline, the TLDR
   and the tags. It needs the thumbnail added, and it must degrade quietly when
   an edition has no picture yet rather than showing a broken image.
2. Two sizes of every picture are needed: the full one for the article, and a
   small thumbnail for the hover card, derived from it automatically. A hover
   card must never download a full-size illustration.

DECISION 23 - DEPLOY UPLOADS THE MINIMUM. NEVER THE WHOLE FOLDER AGAIN
Date: 2026-09-06
Decided by: Nir, after stopping an agent whose upload plan would have
re-sent all 311 MB / 296 image files to the server for a change of about
21 small HTML files. Nir's words: "why do you upload all the images?!?!"

Ruling: before ANY upload to the live server, the agent compares what the
server already has against what actually changed, and uploads ONLY the
difference: the new version folder, the changed root pages, and
pointer.json last. The images folder, and every other big folder that is
already on the server and unchanged, never gets uploaded again by anyone.
"not because the script says so" is not a reason. Check first, upload the
minimum, always.

This order also lives in AGENTS.md at the repository root, which is loaded
automatically into every agent session, so no agent can claim it did not
know.

DECISION 24 - EACH MODEL KEEPS HIS OWN VOCABULARY. ONE TERM, ONE SPELLING
Date: 2026-09-09
Decided by: Nir, after rejecting a proposed "cheap unifier model" that would
have compared tags and concepts across editions and proposed merges for him
to approve. Nir's words: "i want the model itself to have his own world
where he is the boss and he is doing it and it only affects his world. which
is separate from any other model's world."

Ruling: with every question, each edition model receives the list of the
encyclopedia terms and tags HE HIMSELF used in his previous editions - names
only, never the explanations ("the list we pass to each model are the name of
the terms like a few words (for each term). NOT the whole explanation of the
term, which might be a few paragraphs!!!"). He is instructed to reuse an
existing term with exactly the same name and slug, so his world never grows
two versions of one idea under similar names. No judge model, no merge
proposals, no approvals from Nir ("in the future there will be thousands of
terms, i want this done automatically... this should be mechanized
completely"). The eight worlds stay separate forever; each model is the
keeper of his own vocabulary. The law is written into the Bible as an
addition to Part 02 (2.11).

DECISION 25 - THE ONE-TIME CLEANUP OF TERMS WRITTEN BEFORE DECISION 24
Date: 2026-09-09
Decided by: Nir: "about the old terms i want you to go over all of them and
for each model you will see that there is no duplicity please. not in the
future, just this time for the past. to tidy up the existing terms, please."

What was found (all 120 concepts, checked per model inside his own world):
six of the eight models were already clean. Two had each written the same
idea twice under similar names: DeepSeek V4 Pro and GLM 5.3 both used
"open-weights" in their Kimi K3 edition (2026-07-17) and then
"open-weight-model" in their rogue-agent edition (2026-07-21). GLM's
double use of "ai-agent" was NOT a duplicate - same exact slug twice is the
system working: the term continues across stories, which is the point.

What was done: in those two editions only, the later copy "open-weight-model"
was renamed to the first-used name "open-weights" - in the database (term
node, image job, edges), in the edition's files on disk (image, thumbnail,
metadata, concept prompt export, rendering.json), and the reading pages were
rebuilt from the database. The models' own words - the explanations, the
articles, the raw answers in answer.txt - were not touched. From now on
Decision 24 keeps every world clean automatically; this cleanup never needs
repeating.

DECISION 26 - ONE ANSWER, EVERY PICTURE PROMPT. NO SECOND PASS, EVER
Date: 2026-09-09
Decided by: Nir, furious after being told "48 of 48 editions complete" and
then learning the encyclopedia pictures still needed a second round of paid
calls: "why didn't you combine this into the prompts?! put it in your bible
to do this, do not fuck me each and every time!"

Ruling: the edition answer carries the illustration direction for EVERY part
of the edition in the same answer at the same price - the article's
image_prompt AND an image_prompt inside every encyclopedia concept. The JSON
schema makes it a required field, the editorial brief says it in words, the
database stores the concept prompts the moment the edition arrives ($0 extra),
and the law is in the Bible as Part 06 addition 6.9.5. The old second-pass
stage (concept_prompts.py) is retired for all new stories - it may only be
used for pre-2026-09-09 editions missing prompts, and only if Nir says so.

DECISION 27 - A MODEL HANDOFF CONTINUES THE SAME WORLD (THE SEAT)
Date: 2026-12-07
Decided by: Nir, in chat, while preparing the third edition with a new roster:
"didn't i explicitly say that we treat the new model as a continuation of the
one that worked until today?" He then granted permission to correct the Bible:
"you have my permission... i wrote the BIBLE... i am like GOD in this project".

Ruling: replacing a model on the roster does not create a new, empty galaxy.
The new model takes over the SEAT of the model it replaces and CONTINUES that
seat's world. The seat owns one galaxy containing every edition ever written
under it, across all its writers. So when the new writer adds 6 new stories to
a seat that already has 11, the seat's galaxy grows to 17 (11 + 6); the new
stories may link to the inherited ones and those links must render; and the
new writer is shown the seat's own terms, tags and story titles so the
encyclopedia continues under the same names and slugs. Bylines stay honest:
each edition keeps the real model that wrote it; only the seat and its world
persist. There are still eight separate worlds - each now has a memory longer
than any one model's tenure.

The eight continuations for this edition: Claude Sonnet 5 -> Claude Sonnet 5.5;
Gemini 3.7 Flash -> Gemini 4 Hydrogen; GPT 5.6 Terra -> GPT 6.1 Terra;
Grok 4.6 -> MiniMax M4 (xAI seat); Kimi K2.6 -> Kimi K3.1 Pro;
Qwen 3.8 Max -> Qwen4 Max; GLM 5.3 -> GLM 5.4; DeepSeek V4 Pro -> Step 5
(DeepSeek seat).

Law location: Bible Part 10, addition 10.10 (2026-12-07). It extends Part 02,
2.11: the world belongs to the seat, not to the individual model.

DECISION 28 - A MISSING PICTURE PROMPT IS NEVER FAKED OR LEFT BLANK
Date: 2026-12-07
Decided by: Nir, in chat, while preparing the third edition: "if an AI model
did not give you a prompt... i do not want to 'forget about it'... i do NOT
want to remain with nothing there," and then "maximum 3 times ... put him later
in that line ... report it back to me ... short and clear."

Ruling: if a reporter omits the painter's prompt for the article or for any
encyclopedia entry, the machine does not invent one, does not use a
placeholder, and does not publish an empty slot. The missing item goes back
into the waiting queue and is retried LATER (next pass, or about an hour),
never instantly, for a maximum of three attempts with a gap between them. If
it still fails, the machine reports it to Nir at the end, short and plain,
naming exactly the story, the model/seat, and which picture is missing, so Nir
can supply it himself (OpenRouter or wherever). The same
queue/three-tries/clear-report rule covers failures of the local painter
(FLUX). Law location: Bible Part 06, addition 6.9.6.

DECISION 29 - THE IMAGE PAINTER NEVER CHANGES A SHARED ENVIRONMENT
Date: 2026-12-08
Decided by: Nir, in chat, after he noticed the contradiction himself: "why
yesterday you agreed with me that changing versions (of comfy's things) risks
the other projects, like the TTS, that were installed in the same day... and
today you say there is no problem, this sounds illogical." He then granted
permission to write the rule into the Bible: "you have my permission to correct
the BIBLE, i wrote it."

Ruling: on this Linux Mint machine the local image painter may never upgrade or
downgrade anything inside the shared ComfyUI install (/home/nir/ai-art/ComfyUI)
or its shared Python environment (/home/nir/ai-art/venv), because the TTS
studios and other projects depend on them - changing versions there is what
breaks other projects. Compatibility is reached the other way round: keep the
installed packages exactly as they are and run a private CODE-ONLY copy of
ComfyUI at the commit that matches them (proven 2026-12-08 with commit
0cb84e7e + the existing ComfyUI-GGUF node, models mounted read-only, the
existing interpreter, port 8189, --reserve-vram 3, one test image before any
long run). A fresh environment is not automatically safer either - a new venv
with a newer transformers was exactly what broke the render on 2026-12-07.
Only if no matching code version can be found may a truly isolated environment
be built, and it must still never write into shared folders.

Law location: Bible Part 06, addition 6.9.7. General principle: a shared
environment is never moved under other projects' feet; the tool is matched to
it, not the reverse.

DECISION 30 - THERE IS NO DREAMHOST: THE SHELF IS OUR OWN PC
Date: 2026-12-10
Decided by: Nir, correcting the agent in chat: "didn't you write to yourself
that we do not have Dreamhost at all anymore?!? look in the whole fucking
strulovitz website repository and understand the situation and update your
fucking BIBLE correct it!!!"

Ruling: the DreamHost VPS was left entirely on 2026-09-29 and must never be
mentioned as the live host again. The public site is served by one of Nir's
own Linux PCs from the repository's `exports/` folder through Caddy
(127.0.0.1:8081) and the Cloudflare Tunnel. Publication is local: a complete
versioned folder is built under `exports/`, then `exports/current` is pointed
at it (the `hosting/bin/sites-on` script does exactly this; Caddy serves
`exports/current`). Rollback is pointing `exports/current` back at an older
version folder. There is no FTP, no SFTP, no FileZilla and no upload step,
and no password is needed to publish. GitHub remains backup and
documentation only.

Law locations updated: Bible Part 00 LAW 4 (with a dated correction note),
Part 01 (1.1, 1.9, backups), Part 02 (validator wording), Part 04, Part 07
(secrets and incident rollback), Part 12 (12.3 validator, 12.4 runbooks,
12.5 costs, 12.6 calendar), Part 13 (milestone rule).
