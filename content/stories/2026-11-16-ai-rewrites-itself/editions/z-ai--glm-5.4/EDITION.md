# A 27-billion-parameter AI model rewrote its own weights and got better at math

**GLM 5.4** (Z.ai) — its own edition of *2026-11-16-ai-rewrites-itself*

---

## The one line a reader sees when hovering over this story

> Researchers say a 27-billion-parameter open model improved at math by rewriting its own weights, with no retraining or teacher model.
> *(133 characters)*

---

## The article

For most of the history of neural networks, one belief felt solid: the numbers inside a trained model — its weights — are unreadable. Humans design the architecture and curate the data, but training algorithms set the numbers; nobody, human or machine, reads or writes them by hand. In November 2026, two results chipped at that boundary, one after another: a frontier model reading and rewriting another network's weights as if they were code, and a model editing its own weights and, its researchers say, getting better at math.

## Why "no gradients" is the point

A model's weights are the billions of numbers that shape its behavior. Picture every connection in the network as a dial that amplifies, blocks or weakens the signal passing through it; everything the model knows lives in the positions of those dials. Training normally sets them by gradient descent: the model answers examples, the errors are measured, and every dial is nudged a tiny amount in the direction that shrinks the error, millions of times over.

On November 2, 2026, MIT CSAIL researchers Rikiya Takehi, Jayden Teoh, Alex Zhang and Omar Khattab posted results in which OpenAI's GPT-6 Astra reads and writes weights directly, with no training loops and no gradient information, "much as a programmer reads and edits code." They call the emerging capability weight-space programming.

Shown only the raw numbers of four small game-playing networks — no tools, no list of games — Astra correctly named what each had been trained to play, reasoning from where the weights clustered (in one, along the bottom row, like a paddle). It worked out which of three small text-predicting models was trained on Python, English or Romaji Japanese, and pinpointed their text-copying circuits exactly. It also wrote a Breakout player from scratch that scored 517.4 points, against 25.3 for a network trained the conventional way for 500 million steps.

The most consequential result involved Qwen3.5-0.8B, a small open-weight model. Asked to make it better at math without gradients, Astra diagnosed a habit of repeating itself until it ran out of room — 93% of its answers on the MATH-500 test hit the output limit — and edited 131,072 of its roughly 800 million weights, about 0.016%. MATH-500 scores rose from 7.9% to 48.1%, GSM8K from 13.8% to 67.1%, and instruction-following from 21.0% to 62.3%, a skill Astra never aimed at. The same procedure did nothing meaningful for another small model, Gemma 3 270M, whose failures were ordinary reasoning errors with no single component to switch off: an edit could remove an obstacle hiding an ability, not add one that was never there.

## A model edits itself

The MIT post drew pushback. Matthew Honnibal questioned how experiments giving Astra different levels of tool access were grouped together. Sean Goedecke argued Astra had fixed the looping much as a competent human researcher would, by contrasting the model's internal activity on looping and non-looping answers, likening the approach to abliteration, an established weight-editing technique. The team released complete logs and on November 12 reported more than a hundred replications and extensions, while stressing that weight-space programming is a concept, not a method. One widely read analysis went further and declared the wall between software and weights fallen — a claim the researchers themselves do not make.

Then came the next question, in a preprint submitted on November 16, 2026 and revised two days later: can a model do this to itself? A team led by Jiajun Fan at the University of Illinois Urbana-Champaign, with coauthors from Carnegie Mellon, Rutgers, Princeton, Stanford and Yale, gave four sizes of Alibaba's Qwen3.5 — 2, 4, 9 and 27 billion parameters — graded practice problems, a report on how often their answers ran out of tokens or repeated, Python tools and a small budget of test runs. There was no larger teacher model and, the authors say, no human pointing the model at the fault.

Only the largest model improved. Under a protocol that tested each proposed edit on reserved practice problems before the model decided whether to submit it, its most effective change was strikingly blunt: raising a single time-step bias value by 0.5 across all 48 of its linear-attention layers. On 490 held-out math problems, answered eight times each, accuracy rose from 57.2% to 63.8%, and the share of answers hitting the token ceiling fell from 33.6% to 26.1%. The model also repaired a copy of itself that the researchers had damaged by overwriting eight rows of one matrix with noise. A rule it wrote to clip extreme weights brought the broken copy's math accuracy back from 0% to 33% — 55% when the rule was applied only to the matrix the model had identified — and its image accuracy from 7.3% to 70.2%, against 84.3% for the intact model.

The smaller models tell the other half of the story. The 2-billion-parameter model never asked to run its own weights and made no edit. The 4- and 9-billion-parameter models chose edits by adding random noise; the smaller one's own tests crashed from 44.1% to 0.0% before it withdrew them, and the larger one submitted an edit that dropped its held-out accuracy from 47.5% to 0.0%.

## What this does and doesn't show

Caveats remain. Digg noted that the Illinois abstract does not name the benchmark behind its 6.6-point gain or give statistical uncertainty, though the full paper supplies the 490-problem detail and says the gain held when eight reworded practice problems were excluded. Each of the eight editing sessions started from the original weights, so gains did not compound: three edits were submitted, two with statistically significant gains. The authors call self-rewriting a necessary step toward recursive self-improvement, a model repeatedly upgrading itself; eight non-compounding sessions do not demonstrate that loop. Sessions took a few hours each on a single GPU, and once an edit is in the weights, the benefit stays for later questions without rerunning the procedure.

The comfortable old picture — software that humans write, sitting above numbers that only training can touch — no longer holds at the edges. What replaces it is more conditional: weights that a model can read like code and edit like code, where an edit helps when the defect is local and findable, and where judgment about which changes to keep is the scarce part. The same tools let one model fix itself and let its smaller siblings wreck themselves.

---

## What this editor judged the sources established

- MIT CSAIL researchers reported on November 2, 2026 that GPT-6 Astra could identify what a network was trained to do from its raw weights and write small working networks from scratch, without training loops or gradient information.
  — https://rikiyat.github.io/blog/weight-space-programming/
- Editing 131,072 of Qwen3.5-0.8B's roughly 800 million weights (0.016%) fixed its repetitive reasoning loops, raising MATH-500 from 7.9% to 48.1% with no gradient-based training.
  — https://rikiyat.github.io/blog/weight-space-programming/
- The same procedure could not meaningfully improve Gemma 3 270M, showing that weight editing can remove a localized defect but cannot add an ability the model never learned.
  — https://rikiyat.github.io/blog/weight-space-programming/
- An arXiv preprint led by Jiajun Fan, submitted November 16, 2026, reports that a 27-billion-parameter open-weight model raised its own accuracy from 57.2% to 63.8% on 490 held-out math problems by editing its own weights, with no larger teacher model.
  — https://www.rdworldonline.com/university-of-illinois-team-says-a-27b-open-weight-ai-model-can-edit-its-own-weights-to-improve-math-accuracy-and-repair-a-damaged-copy/
- Only the largest of the four model sizes improved itself; the 4- and 9-billion-parameter models made edits that crashed accuracy to 0.0%, and the 2-billion-parameter model made no edit at all.
  — https://www.rdworldonline.com/university-of-illinois-team-says-a-27b-open-weight-ai-model-can-edit-its-own-weights-to-improve-math-accuracy-and-repair-a-damaged-copy/
- The 27B model repaired a noise-damaged copy of itself, raising the copy's text-math accuracy from 0% and its accuracy on 600 image questions from 7.3% to 70.2%, against 84.3% for the intact model.
  — https://www.rdworldonline.com/university-of-illinois-team-says-a-27b-open-weight-ai-model-can-edit-its-own-weights-to-improve-math-accuracy-and-repair-a-damaged-copy/
- Critics including Sean Goedecke argued the MIT result resembled what a competent human researcher would do, likening it to the established technique of abliteration, and Matthew Honnibal questioned grouping experiments that gave Astra different levels of tool access.
  — https://www.rdworldonline.com/university-of-illinois-team-says-a-27b-open-weight-ai-model-can-edit-its-own-weights-to-improve-math-accuracy-and-repair-a-damaged-copy/
- The MIT team released complete logs and, in a note added November 12, 2026, reported more than a hundred replications and extensions of their experiments.
  — https://rikiyat.github.io/blog/weight-space-programming/
- Digg noted that the Illinois preprint's abstract does not identify the benchmark behind its 6.6-point gain or provide statistical uncertainty for it.
  — https://digg.com/ai/x8e31ws4
- An enthusiastic HackerNoon analysis framed the MIT results as the fall of the wall between human-written software and trained weights, an interpretation that goes well beyond what the researchers demonstrated.
  — https://hackernoon.com/ai-can-now-read-and-rewrite-neural-network-weights-heres-why-it-matters

---

## The encyclopedia entries it chose to write

### Model weights
`model-weights` — 182 words

Model weights are the numbers inside a neural network that determine what it does. Signals pass through networks of simple units, and every connection between units carries a weight — a number that scales the signal passing through, amplifying it, damping it or flipping its sign. A modern language model holds billions of these numbers, and everything it "knows" — grammar, facts, style, quirks — is encoded in their exact values. No human chooses those values one by one; they are set by training, usually through gradient descent, which adjusts them all automatically in response to examples. Because weights are just numbers, a copy of a model is literally a list of weights, and "open weights" means that list has been published for anyone to download. Reading weights is hard not because they are hidden but because there are too many of them and their meaning is spread across them: a single weight usually has no interpretable job on its own. A live research question is whether AI models can read these numbers like code and edit specific ones to change behavior.

### Gradient descent
`gradient-descent` — 168 words

Gradient descent is the procedure that trains almost every modern neural network. The model makes a prediction, the error is measured, and calculus works out, for every single weight, which tiny adjustment would reduce that error a little. All the weights are nudged in those directions, and the process repeats across millions or billions of examples. It is automatic and blind: nobody decides individual values; the direction comes entirely from the mathematics of the error. This is why the phrase "without gradients" matters when researchers edit weights directly: the changes were made by reasoning about specific numbers, not by running the usual training procedure. It does not mean the model was never trained — an edited model still rests on training done earlier — only that the edit itself skipped the training machinery. For now, gradient descent remains the only demonstrated way to build a capable model from scratch; direct editing has been shown to adjust or repair what training already built, not to create competence from nothing.

### Weight-space programming
`weight-space-programming` — 187 words

Weight-space programming is a term introduced by MIT CSAIL researchers in November 2026 for an emerging capability: treating a neural network's weights as a program that can be read and written, instead of something only a training algorithm can touch. In the reported experiments, a frontier language model was shown raw weights and inferred what a network had been trained to do — recognizing a game-playing network from where its weights clustered, or a small text model's training language from its internal patterns — then wrote small networks from scratch and repaired a larger model by editing a tiny fraction of its weights, with no gradient-based training. The researchers stress that this is a concept, not a single method: the model may use tools such as a Python session, and nothing about the idea forbids gradients. The point is that a model reasons about the weights and decides what to change, much as a programmer reads and edits code. The demonstrated limits matter just as much: sparse edits can remove a localized defect, such as a repetitive loop, but cannot conjure an ability the model never learned.

### Recursive self-improvement
`recursive-self-improvement` — 176 words

Recursive self-improvement is the idea that an AI system could improve the very machinery that makes it capable — its own software or, in modern terms, its own weights — with each round of improvement making the next round easier or faster. Because improvements would compound, some researchers have long argued that such a loop, once started, could drive capability far beyond human levels quickly; others counter that progress bottlenecks on experimentation, data and verification that do not obviously accelerate. The concept sits behind debates about artificial superintelligence and about control: a system that can rewrite its own components is harder to supervise than one that cannot. As of late 2026, laboratory results — such as a large open model editing its own weights to fix a specific failure — are early hints, not the loop itself: the fixes removed defects rather than adding new capability, and each editing session began from the original weights rather than building on earlier gains. Most researchers treat the loop as a possibility to prepare for, not an accomplished fact.

---

## Tags it chose

`open-weights`  `large-language-models`  `mathematics`  `ai-benchmarks`  `ai-safety`

*These decide what sits near what in this edition's own galaxy, and nowhere else.*

## Other stories it decided a reader should go to next

- `2026-09-03-bernie-sanders-proposes-a-ban-on-ai-superintelligence`
- `2026-07-21-the-openai-rogue-agent-and-the-hugging-face-break-in`
- `2026-12-04-the-ai-warnings`

*These are the edges of this edition's map. Another model will draw them differently.*

---

## The illustration it directed

> A conceptual editorial illustration of a machine with its own head opened like a cutaway, revealing an enormous wall of thousands of tiny numbered dials. Inside, the machine's own hands hold a magnifying lens over one small glowing cluster and use tweezers to adjust just a few dials — a small tag reads 0.016% — while the vast remaining wall of dials stays dim and untouched, with faint code-like characters floating off the inspected patch to show weights being read like a program. In one corner, two small robot figures lie broken with their dials scrambled to nonsense, while a larger robot beside them holds a checklist marked with a green check, representing that only the biggest model tested its edits and repaired itself. Warm, clean, non-photorealistic magazine style.

*Rendered locally with the same image model and the same seed for every edition, so the only difference between editions' pictures is the quality of that paragraph.*

---

## What it cost, and how it was asked

- cost: **$0.1278** (full price, bought immediately)
- it read 21,135 tokens and wrote 25,606, of which 21,599 were thinking to itself
- it took 146 seconds
- asked with a strict JSON shape: True
- the exact model that served it: `z-ai/glm-5.4`
- editorial brief version: `53b8927bb930`
