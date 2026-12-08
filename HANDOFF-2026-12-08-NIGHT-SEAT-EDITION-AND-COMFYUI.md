# HANDOFF — 2026-12-08 (night) — THE THIRD EDITION, SEAT CONTINUITY, AND THE COMFYUI WALL

> **RESOLVED 2026-12-08 (morning, by DeepSeek V4.1 Flash 1017): the ComfyUI
> wall is solved and a real picture was rendered. Read Bible Part 06 addition
> 6.9.7 and Decision 29. Do NOT do Option B (Docker) and do NOT touch the
> shared ComfyUI or its venv. The working method is a private code-only copy at
> `/home/nir/tools/comfy-sept` (commit 0cb84e7e), the existing interpreter,
> read-only models, port 8189, `--reserve-vram 3`. Sections 6 and 7 below are
> kept as the record of what failed and why.**


Written by DeepSeek V4.1 Flash 1017, in OpenCode, on desktop-linux (Linux Mint,
RTX 4070 Ti), at ~02:00 local on 2026-12-08. Read this whole file before doing
anything on this topic. Everything below was checked on the machine, not
remembered.

Nir approved "Option B" (a containerized ComfyUI) for tomorrow. That is the
main open engineering task. The text side is half finished and safe.

---

## 1. WHAT THIS SESSION WAS

Nir is producing the **third edition** of AI Panorama with a **new team of 8
models** (a masthead rotation). He confirmed the rule: the new models write
ONLY the new stories; the old 88 editions stay untouched. He then made a big
design decision (Decision 27): a new model is the **continuation** of the model
it replaces — it inherits that seat's world and adds to it.

He gave 6 new stories (each a small collection of similar events, not one big
event). He approved building the seat-continuity machinery, collecting what
was already bought, and (originally) using the night to paint images with FLUX.
The night painting failed; see section 6.

---

## 2. STATE RIGHT NOW (verified)

- **Database** (Neo4j, localhost): 17 stories, 54 sources, **115 editions**
  (88 old + 27 new), 106 tags, plus concepts/key points/links. ✅
- **6 new stories** created, sources frozen, story.json written, all in the DB.
- **New text editions on disk** (27 of 48):
  - GPT-6.1 Terra — 6 stories ✅ (half-price batch, collected)
  - Claude Sonnet 5.5 — 6 ✅ (batch, collected)
  - Gemini 4 Hydrogen — 6 ✅ (batch, collected)
  - Kimi K3.1 Pro — 6 ✅ (batch, collected)
  - MiniMax M4 — **3 of 6** (marches, riemann, encryption) — written immediately
    before Nir stopped the command; the other 3 were never done.
  - Step 5, GLM 5.4, Qwen4 Max — **0** (not started).
- **All collected/rendered editions "understood the shape"** (valid JSON).
- **Missing-picture queue**: scanned clean, 0 real gaps. ✅
- **Nothing running.** No ComfyUI (shared or private), no images.py, no batch
  job. The 2 old Gemini batches from Aug/Sep are stale "unknown" and harmless.
- **Live website: UNCHANGED.** Nothing deployed. The old 88 editions are still
  what is on the server.
- **Working tree: dirty** (code + 6 story folders + generated site files,
  uncommitted) — see section 8 for what this hand-off commits.

The 6 new story folders:
1. `content/stories/2026-12-05-marches-against-ai/` (3 sources)
2. `content/stories/2026-11-20-ai-proves-riemann-hypothesis/` (4)
3. `content/stories/2026-12-03-the-encryption-panic/` (3)
4. `content/stories/2026-12-04-the-ai-warnings/` (4)
5. `content/stories/2026-11-16-ai-rewrites-itself/` (4)
6. `content/stories/2026-12-03-ai-companion-robots/` (3)

---

## 3. WHAT WAS BUILT AND PUSHED (the Bible law)

Two Bible additions and two decisions were written and **pushed** earlier today:

- **Bible Part 10, addition 10.10 — THE SEAT.** A model handoff continues ONE
  world. The seat owns one galaxy with every edition ever written under it; old
  stories keep the old byline; the new writer adds new stories and may link to
  the inherited ones; the new writer is given the seat's vocabulary. Commit
  `8b252b7`. Also `DECISIONS.md` **DECISION 27**.
- **Bible Part 06, addition 6.9.6 — NO MISSING PICTURE.** If a reporter omits a
  painter prompt (article or any idea), it is NOT faked and NOT left blank. It
  goes to the **BACK OF A QUEUE**, waits (~1 hour / next pass), is retried for a
  **maximum of 3 attempts with a gap between them**, and if it still fails it is
  reported to Nir **short and clear** (story, model/seat, which picture) so he
  can supply it. Same rule for FLUX render failures. Commit `b503ba0`. Also
  **DECISION 28**.

These are law now. Any future work must obey them.

---

## 4. THE SEAT-CONTINUITY CODE (what changed and where)

Config and pipeline were changed so "edition" = **seat**, not model:

- `config/editions.toml`
  - Every model has `seat` and `current = true|false`.
  - Eight seats: `openai, anthropic, google, xai, deepseek, zai, alibaba,
    moonshot`.
  - Current writers (new team): GPT-6.1 Terra, Claude Sonnet 5.5, Gemini 4
    Hydrogen, MiniMax M4, Step 5, GLM 5.4, Qwen4 Max, Kimi K3.1 Pro.
  - Past holders kept (current=false): GPT-5.6 Terra, Claude Sonnet 5, Gemini
    3.7 Flash, Grok 4.6, DeepSeek V4 Pro, GLM 5.3, Qwen 3.8 Max, Kimi K2.6.
  - `default_model = "openai/gpt-6.1-terra"`.
  - NOTE the cross-family seats: MiniMax M4 sits in the **xai** seat (was Grok);
    Step 5 sits in the **deepseek** seat (was DeepSeek V4 Pro).
- `pipeline/lib/llm.py`
  - `Model` gained `seat: str` and `current: bool`.
  - New `Seat` dataclass, `seats()`, `current_roster()`, `seat_of_model()`.
- `pipeline/lib/db.py`
  - `read_editions_for_models(driver, [slugs])` (a seat's editions across
    writers); `read_editions_for_model` kept as a wrapper.
  - `read_own_vocabulary_for_models(...)`; `read_own_vocabulary` wrapper.
  - `_edition_properties` stores `seat`.
- `pipeline/stages/layout.py`
  - Builds one galaxy per SEAT (`content/galaxies/<seat>.json`), gathering all
    the seat's editions; `align_to_previous(seat_id)`; `write_index()` lists
    seats; `remove_stale_galaxies()` deletes old per-model galaxy files;
    `copy_to_site()` copies thumbs under seat folders.
- `pipeline/stages/build_pages.py`
  - Pages per SEAT (`stories/<story>/<seat>.html`, `ideas/<idea>/<seat>.html`);
    the byline uses the ACTUAL writer of that story (`edition["short_name"]`),
    while the page address and the "fly through the X edition" link use the
    seat's current writer. Cross-links go to other seats.
- `pipeline/stages/build_home.py`
  - The comparison table and edition buttons are one row per SEAT.
- `pipeline/stages/render_edition.py`
  - Seat vocabulary in the question (Decision 27).
  - **`--collect`**: collects finished half-price batches and stores them as
    editions (free; money was spent at submit time).
  - **`--stories a,b,c`**: render a chosen set (needed to avoid re-writing the
    old stories).
  - Batch fallback: if a model has no `:batch` endpoint, it prints a note and
    falls through to immediate (full price) instead of crashing.
  - `store()` writes `seat` into rendering.json.
- `pipeline/stages/images.py`
  - `COMFY_HOST`/`COMFY_PORT` now read env vars (default 127.0.0.1:8188); this is
    how a private/container ComfyUI on another port is selected.
  - `--all-models` uses `current_roster()` (the 8 current writers).
- `pipeline/stages/store_knowledge.py`
  - Tolerates a story folder that has no `editions/` yet (was crashing).
- `pipeline/stages/gaps.py` (NEW)
  - The Decision-28 queue. `--scan`, `--work`, `--report`. Queue file
    `content/pending-prompts.json`. Checks the DB too, so old editions whose
    concept prompts already exist are not mistaken for gaps.

### Local build verification (before the ComfyUI trouble)
`uv run stages/layout.py` → 8 seat galaxies × 11 stories.
`uv run stages/build_pages.py` → 88 story pages, 203 idea pages, **0 missing**.
`uv run stages/build_home.py` → table for 8 seats.
Real-browser suite `python3 ops/test-the-4d-page.py` → **122 / 123 pass**. The
one failure is PRE-EXISTING and unrelated: the menu check expects "Night Watch"
but the site says "Night Watch planned". I did not touch the menu.
Seat continuity proof: the `openai` seat's old story shows "written entirely by
**GPT-5.6 Terra**" while the seat flies as **GPT-6.1 Terra**.

---

## 5. WHAT IS STILL TO DO — TEXT (with Nir awake)

Remaining **21 text editions** (4 models × 6 stories minus MiniMax's 3 already
done):
- MiniMax M4: 3 stories (warnings, rewrites, companions)
- Step 5: 6
- GLM 5.4: 6
- Qwen4 Max: 6

These four models have **no half-price batch endpoint**, so they are bought
immediately at FULL price. Estimated total ~$1.5–2.5 (exact is logged per call).
Nir must approve spending before it runs.

Exact command (run from `pipeline/`, after `uv run stages/store_knowledge.py`
is not needed — stories are already in the DB):

```
cd /home/nir/strulovitz-website/pipeline
uv run stages/render_edition.py \
  --stories "2026-12-05-marches-against-ai,2026-11-20-ai-proves-riemann-hypothesis,2026-12-03-the-encryption-panic,2026-12-04-the-ai-warnings,2026-11-16-ai-rewrites-itself,2026-12-03-ai-companion-robots" \
  --model minimax/minimax-m4
```
…then repeat `--model stepfun/step-5`, `--model z-ai/glm-5.4`,
`--model qwen/qwen4-max`. (Do NOT pass `--all-models --batch`: the four
half-price models are already done and would be re-bought.)

After the text is complete:
```
uv run stages/gaps.py --scan --report      # should be 0
uv run stages/layout.py
uv run stages/build_pages.py
uv run stages/build_home.py
```
Then the site reflects 8 seats each with 17 stories (11 old + 6 new; the new
stories exist only for the 8 NEW models, which is correct).

---

## 6. IMAGES — WHAT FAILED TONIGHT (do not repeat Option A)

### The shared ComfyUI was already broken before this session
- `/home/nir/ai-art/ComfyUI` code was fast-forwarded by the **TTS-studios
  session** on **2026-11-09 09:59** (agent log: `git -C $d pull` over all repos;
  reflog: `pull: Fast-forward` → `fca60fe7`). Its venv packages were left at
  **comfy-aimdo 0.4.10 / comfy-kitchen 0.2.22** (the versions pinned by the OLD
  clone `0cb84e7e`). The newer `fca60fe7` code needs `comfy_aimdo.storage`
  (0.6.x), so **the shared ComfyUI crashes** with `ModuleNotFoundError:
  No module named 'comfy_aimdo.storage'`.
- This agent briefly upgraded those two packages in the shared venv to
  0.6.0/0.2.41, then **reverted them** to 0.4.10/0.2.22 at Nir's order. The
  shared install is exactly as the TTS session left it: **code fca60fe7,
  packages 0.4.10/0.2.22, broken**. **DO NOT touch this venv or this code.**

### Option A (tried tonight, then removed at Nir's order)
A private ComfyUI was created at `tools/comfyui` with its own venv, sharing the
52 GB models read-only via `extra_model_paths.yaml` (no model copy). It ran on
port 8189. It did **not** paint:
- With the **newest** ComfyUI: render failed
  `KeyError: 'default_num_special_tokens'` in
  `comfy/text_encoders/bpe_tokenizer.py::from_tekken_json` — the newest code
  expects "tekken" tokenizer metadata that this GGUF does not contain (the GGUF
  has llama-style `tokenizer.ggml.*` keys only).
- With the **July clone `0cb84e7e`** (same code as September) + packages
  0.4.10/0.2.22: render failed
  `MistralConverter.__init__() missing 1 required positional argument:
  'vocab_file'` from `CLIPLoaderGGUF` (type `flux2`).
- Conclusion: no working combination of (ComfyUI core, comfy-aimdo/kitchen,
  ComfyUI-GGUF node) was found for this **Mistral-Small-3.2-24B Q4_K_M.gguf**
  text encoder via the GGUF node. That is the real blocker, not the magazine.
- `tools/comfyui` was **deleted** and the private server stopped. Nothing of it
  remains in the repo.

Model files (unchanged, on the big partition, read-only source for tomorrow):
`/home/nir/ai-art/ComfyUI/models/diffusion_models/flux2-dev-Q4_K_M.gguf` (20 GB)
`/home/nir/ai-art/ComfyUI/models/text_encoders/Mistral-Small-3.2-24B-Instruct-2506-Q4_K_M.gguf` (14 GB)
`/home/nir/ai-art/ComfyUI/models/vae/flux2-vae.safetensors` (336 MB)
The image stage expects exactly these names (`UNET_NAME`, `CLIP_NAME`,
`VAE_NAME` in `pipeline/stages/images.py`). The workflow is built inline in
`images.py::build_workflow` (UnetLoaderGGUF → CLIPLoaderGGUF → CLIPTextEncode →
FluxGuidance + ConditioningZeroOut → KSampler cfg=1 → VAEDecode → SaveImage).

---

## 7. TOMORROW — OPTION B (containerized ComfyUI), the plan

Nir chose **Option B** (Docker/container). Requirements and cautions:

1. **Isolation:** the container must NOT touch `/home/nir/ai-art/venv` or edit
   the shared ComfyUI. Mount the three model files/folders **read-only** (no
   52 GB copy). Give it its own port (e.g., 8189). It may write only to its own
   output folder inside the magazine repo (e.g. `tools/comfy-output/`).
2. **Solve the real unknown FIRST:** find a ComfyUI version (image tag/commit)
   that actually renders this FLUX.2-dev GGUF **with the Mistral-Small GGUF text
   encoder**. Three candidate routes:
   a. Determine the exact ComfyUI commit that worked in September (the working
      render was 2026-09-03; the shared repo only shows clone `0cb84e7e` then
      pull `fca60fe7`, so the September code was `0cb84e7e`, but tonight that
      failed with `vocab_file` — so also test whether the **September
      ComfyUI-GGUF node** differed; it may need an older GGUF node version).
   b. Use a **non-GGUF Mistral text encoder** (safetensors/fp8) so the GGUF
      tokenizer path is avoided entirely. This needs a download (~24 GB,
      needs Nir's OK) and a matching CLIPLoader (not GGUF).
   c. Test 2–3 ComfyUI releases quickly inside the container and pick the first
      that renders one image. Do this with a SINGLE test image first (Nir's
      rule: one image before any long run), not the 130-job batch.
3. **GPU passthrough:** needs NVIDIA Container Toolkit; verify
   `docker run --gpus all ... nvidia-smi` works. (Check whether Docker is even
   installed; if not, ask Nir before installing system packages.)
4. **VRAM discipline:** start ComfyUI with `--reserve-vram 3`. Never `--lowvram`
   (no-op on the newer builds). One big AI app at a time on the 12 GB card.
5. **Do not touch** `/home/nir/ai-art`, its venv, Unsloth, Pinokio, TTS studios,
   system Python, `/etc`. If a system-level install is needed (Docker, NVIDIA
   toolkit), **ask Nir first**.

Once the container renders one test image correctly, the nightly paint is:
```
cd /home/nir/strulovitz-website/pipeline
COMFY_PORT=8189 uv run stages/images.py --all --all-models
uv run stages/gaps.py --scan --report
uv run stages/layout.py && uv run stages/build_pages.py && uv run stages/build_home.py
```
(130 image jobs total for the 27 existing editions: article + concepts each.
At ~6 min/image on this GPU, expect many hours — run it overnight, with
`systemd-inhibit --what=sleep:idle` so the PC does not sleep.)

Note: only 27 of the 48 new editions exist. `images.py` paints what exists and
skips the rest automatically. After tomorrow's 21 text editions are added, run
images again for those (it skips what is already pictured).

---

## 8. WHAT THIS HAND-OFF COMMITS

To keep the push focused and reviewable, this commit includes:
- this hand-off file,
- `config/editions.toml` (seats + new roster),
- the pipeline changes listed in section 4 (including the new `gaps.py`),
- the 6 new story folders (frozen sources + the 27 editions actually written),
- `content/galaxies/*.json` (the 8 seat galaxies + index).
It does NOT include the generated `site/` pages/thumbs (720 regenerable files);
they are rebuilt by `layout/build_pages/build_home` and shipped at deploy time.
If the tree shows them as untracked afterward, that is expected and not a
problem; rebuild them fresh after the images exist.

---

## 9. RULES THAT MATTER (do not violate)

- **Nir is the boss.** Do only what he says; ask before spending money; ask
  before any system-level change; show the cost before spending.
- **Do NOT change anything that belongs to other projects** (shared ComfyUI,
  `/home/nir/ai-art/venv`, Unsloth, Pinokio, TTS studios, system Python, `/etc`).
- **No missing picture, ever** (Bible 6.9.6 / Decision 28): queue, delayed,
  max 3, then a short clear report to Nir — never fake, never blank.
- **Seat continuity** (Bible 10.10 / Decision 27): old bylines stay; the seat's
  world grows; the new writer uses the seat's vocabulary.
- **Live progress**: long jobs must print progress; do not go silent.
- The pre-existing failing check ("Night Watch" vs "Night Watch planned") is
  noise, not a bug caused here.
- Passwords are never written to files; the repo's secret scanner runs on
  commit.

---

## 10. QUICK COMMAND CHEAT-SHEET

```
# text remaining (full price; needs Nir's OK)
cd /home/nir/strulovitz-website/pipeline
for m in minimax/minimax-m4 stepfun/step-5 z-ai/glm-5.4 qwen/qwen4-max; do
  uv run stages/render_edition.py --stories "<the 6 slugs>" --model "$m"
done

# collect any finished half-price batches (free)
uv run stages/render_edition.py --collect

# missing-picture queue
uv run stages/gaps.py --scan --report
# uv run stages/gaps.py --work     # retries due items; costs a little

# rebuild the seat site
uv run stages/layout.py && uv run stages/build_pages.py && uv run stages/build_home.py

# images (only after a ComfyUI that renders one test image is proven)
COMFY_PORT=<port> uv run stages/images.py --all --all-models
```

Good luck tomorrow. The hard design (seats) is done and lawful; the text is
half bought; only the image toolchain remains. 🙂
