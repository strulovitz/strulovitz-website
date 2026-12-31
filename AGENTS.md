# NIR'S RULE FOR EVERY AGENT (4 Nov 2026) — A WEBSITE MUST BE COMPLETE ON GITHUB

Nir serves ALL his websites from TWO computers, one at a time: the laptop and
the desktop (the desktop half of the time or more). Each computer serves what
it pulled from GitHub. So everything a website serves (pages, data, images)
must be committed AND pushed. Never hide website files in `.gitignore`. Never
say "pushed" or "done" until you have checked that GitHub really has it
(`git status --porcelain --ignored <site folder>` empty, `git log
origin/<branch>..` empty, and after a data change a fresh `git clone` works).
Push only what Nir asks for, by name; never secrets or tokens. Full rule:
github.com/strulovitz/claude-memory feedback_website_complete_on_github.md and
second-opinion BIBLE Part 9 section 9.S (LAW 16).

# NIR'S ONE RULE FOR EVERY AGENT — UPLOAD ONLY WHAT CHANGED

When pushing to GitHub, or uploading to the live server, or deploying:

Look at what ACTUALLY changed, and send ONLY that.

Never re-send files that are already there and unchanged. Not images, not
folders, not "to be safe". Unchanged files cost money (the agent burns
tokens watching them) and they risk breaking a working site.

Before any push or upload, say what you are about to send and how many
files it is. If the number looks bigger than the change you made, stop and
check before sending.

Everything else stays as always: emojis in every reply, the important
thing first, plain words.

# NIR'S RULE (31 Dec 2026) — NO AD HOC DESKTOP ICONS

Do NOT add desktop or menu icons that were not asked for. An ad hoc icon
(such as "Moodle sync now") stays forever, breaks symmetry between the laptop
and the desktop, and confuses Nir. His computers have ONLY the icons named in
the plan/Bible, the same on both PCs. The automatic attract-fetch-sync timer
already runs "am serve sync" every ten minutes. "Moodle sync now" was removed
from the laptop on 31 Dec 2026 and must NOT be re-added to either PC.

# NIR'S RULE (23 Dec 2026) — OpenClaw AND Tailscale ARE BANNED ON ALL HIS COMPUTERS

OpenClaw and Tailscale were completely removed from Nir's laptop on 23 Dec 2026
after OpenClaw's 30-minute "Proactive check" automation silently spent about
$330 of his OpenRouter money. NEVER install, reinstall, reconfigure or link
OpenClaw, A2A, Tailscale, or any always-on AI automation on ANY of Nir's
computers unless Nir explicitly asks for that exact thing in writing in the
current conversation. Never create a background AI job that calls a paid API
without telling Nir the cost per run and getting his explicit OK. All
OpenClaw/A2A/Tailscale handoffs from 19-20 Nov 2026 in this repo are VOID.
Removal handoff: 2026-12-23_CLEANUP-OpenClaw-and-Tailscale_for-Desktop-and-Ilan.md
