# Qwen3.5-27B rewrote its own weights and gained 6.6 points on math tests

**Qwen4 Max** (Alibaba) — its own edition of *2026-11-16-ai-rewrites-itself*

---

## The one line a reader sees when hovering over this story

> Researchers say a 27B Qwen model edited its own weights and gained 6.6 points on unseen math problems, under human-set rules.
> *(125 characters)*

---

## The article

Strip away the chat window and a language model is a list of numbers. They are called weights, and they hold everything it knows and every habit it has. Training writes them; afterwards they sit still. The model can read your question and write an answer, but it cannot see the numbers that make it the thing doing the reading. Two pieces of work in November 2026 report that this has changed.

## One model repairs another

On 2 November, Rikiya Takehi, Jayden Teoh, Alex Zhang and Omar Khattab published results they called weight-space programming: treating a network’s weights like source code, to be read and edited by a language model instead of left to a training algorithm. Their programmer was GPT-6 Astra. Given the raw weights of four small game-playing networks — no names, no chance to run them — it named the game each had learned. Asked to write a Breakout player from nothing, it produced one scoring 517.4, against 25.3 for a conventionally trained agent given 500 million practice steps; on Seaquest the trained agent won, 88.9 to 53.1.

The repair that drew attention was on Qwen3.5-0.8B, a small model that gets stuck repeating itself until it runs out of room: 93% of its answers on the MATH-500 test hit the token ceiling. Astra changed 131,072 of its roughly 800 million weights — 0.016% — and MATH-500 rose from 7.9% to 48.1%. Instruction-following, which nobody had targeted, went from 21.0% to 62.3%. No gradients were allowed: not the training signal that nudges every weight after each attempt, but reasoning about which numbers to change, then testing.

## Then the model repairs itself

A preprint posted to arXiv on 16 November and revised on 18 November, by Jiajun Fan and ten coauthors at the University of Illinois and five other universities, turned the trick inward. Four sizes of Alibaba’s Qwen3.5 — 2, 4, 9 and 27 billion parameters — got the same kit: graded practice problems, a report on how often their answers ran out of room or fell into repetition, access to their own internal activity, Python tools for editing weights, and a limited number of test runs. Only the 27B model improved.

Its best edit raised one setting, the time-step bias, by 0.5 across all 48 linear-attention layers. On 490 math problems it had not seen, each answered eight times, accuracy went from 57.2% to 63.8%. That is the 6.6-point gain reported by Digg, which complained that the abstract never named the test behind it.

The team also handed the intact model a copy of itself with eight rows of one layer overwritten with noise; the copy scored 0% on 200 unseen text problems. Told something was corrupted, the model located the matrix and wrote a rule clipping any weight more than 15 times its matrix’s median size. Applied to that matrix alone, accuracy returned to 55%, against the intact model’s 58.5%. The version the model submitted also clipped 19 neighbouring matrices and recovered only 33%. Developed entirely on text, the repair carried to pictures: 7.3% to 70.2% on 600 image questions, where the intact model scored 84.3%.

## Most of the “self” was scaffolding

The biggest gain did not come from a model left alone. It came under a revised protocol in which the researchers’ framework tested each proposed edit on reserved practice problems before the model could submit it. Without that check, the model compared its internal activity on answers that finished against answers that ran out of room, adjusted two matrices in layer 8, and gained 1.1 points instead of 6.6.

Nor was it a ladder. R&D World reports that each of the first eight sessions started from the original weights: three edits submitted, two statistically significant, every candidate discarded in three sessions, proposals withdrawn in two. Digg describes eight consecutive sessions across which accuracy “only rose”. Those are different pictures, and the detailed one does not support a ratchet: nothing in the reported run compounds.

The smaller models are the sharper warning. The 2B never asked to run its own weights. The 4B and 9B picked edits by adding random noise; the 4B tested itself down from 44.1% to 0.0% and withdrew, while the 9B submitted an edit that took its held-out accuracy from 47.5% to 0.0%. Same tools, same permission, opposite outcomes.

There is also a ceiling. The MIT team ran the same pipeline on Gemma 3 270M, which rarely loops, and got nothing: 6.8% before, 7.7% at best. Removing a loop lets a model finish answers it could already work out. It cannot install arithmetic that was never there.

## Where the accounts part company

The most enthusiastic write-up, by Thomas Cherickal on HackerNoon, says Astra spotted a sycophantic model — one trained to flatter rather than tell the truth — from raw weights. The researchers’ own post says the opposite: from weights alone Astra failed all four attempts, and succeeded only when allowed to watch where the models’ attention went while they ran on texts it wrote. Cherickal’s larger claims about machine self-awareness and an engineered conscience are his speculation, not findings.

Two developers criticised the MIT work, according to R&D World: Matthew Honnibal questioned grouping experiments that gave Astra different levels of tool access, and Sean Goedecke argued the loop fix is what a competent human researcher would have done, akin to the existing weight-editing trick called abliteration. The authors call weight-space programming a concept rather than a method, note they never compared Astra with human interpretability researchers, and have published every log.

What would settle the larger claim is not one edit but a chain: sessions that begin from the last edited weights and keep climbing, on named tests, with the uncertainty shown. Until then the honest version is narrower and still odd. The numbers that make a model can be read and rewritten by a model — and so far, every demonstration has depended on people deciding which changes count.

---

## What this editor judged the sources established

- GPT-6 Astra edited 131,072 of Qwen3.5-0.8B's roughly 0.8 billion weights (0.016%) with no gradients allowed, raising MATH-500 from 7.9% to 48.1% and IFEval from 21.0% to 62.3%.
  — https://rikiyat.github.io/blog/weight-space-programming/
- The researchers report that Astra could not identify the sycophantic model from raw weights in any of four attempts, and succeeded only when allowed to see attention patterns while the models ran on texts it wrote itself.
  — https://rikiyat.github.io/blog/weight-space-programming/
- The same editing pipeline produced no established gain on Gemma 3 270M, a model that rarely loops: MATH-500 went from 6.8% to at best 7.7%.
  — https://rikiyat.github.io/blog/weight-space-programming/
- The 27B Qwen3.5 model's most effective self-edit raised the time-step bias by 0.5 across all 48 linear-attention layers, lifting accuracy on 490 held-out math problems (eight answers each) from 57.2% to 63.8%.
  — https://www.rdworldonline.com/university-of-illinois-team-says-a-27b-open-weight-ai-model-can-edit-its-own-weights-to-improve-math-accuracy-and-repair-a-damaged-copy/
- Each of the first eight sessions started from the original weights; the model submitted three edits, two statistically significant, discarded all candidates in three sessions and withdrew its proposal in two.
  — https://www.rdworldonline.com/university-of-illinois-team-says-a-27b-open-weight-ai-model-can-edit-its-own-weights-to-improve-math-accuracy-and-repair-a-damaged-copy/
- The 9B model submitted a noise-based edit that dropped its held-out accuracy from 47.5% to 0.0%, while the 4B model tested its way from 44.1% to 0.0% and withdrew its edits.
  — https://www.rdworldonline.com/university-of-illinois-team-says-a-27b-open-weight-ai-model-can-edit-its-own-weights-to-improve-math-accuracy-and-repair-a-damaged-copy/
- A clipping rule the model developed on text math problems also repaired image performance, taking the damaged copy from 7.3% to 70.2% on 600 image questions, against the intact model's 84.3%.
  — https://www.rdworldonline.com/university-of-illinois-team-says-a-27b-open-weight-ai-model-can-edit-its-own-weights-to-improve-math-accuracy-and-repair-a-damaged-copy/
- Digg reports a 6.6-point gain from self-rewriting but notes the abstract does not identify the benchmark behind it or give statistical uncertainty.
  — https://digg.com/ai/x8e31ws4
- Digg describes eight consecutive sessions across which the model's accuracy only rose, a framing that differs from R&D World's account of eight sessions each restarting from the original weights.
  — https://digg.com/ai/x8e31ws4
- Thomas Cherickal's HackerNoon article states that Astra determined which of two language models was sycophantic from their raw weights, and argues weight editing leads to machine self-awareness.
  — https://hackernoon.com/ai-can-now-read-and-rewrite-neural-network-weights-heres-why-it-matters
- Developers Matthew Honnibal and Sean Goedecke criticised the MIT work — for grouping experiments with unequal tool access, and for presenting a fix a competent human researcher would have made, similar to abliteration.
  — https://www.rdworldonline.com/university-of-illinois-team-says-a-27b-open-weight-ai-model-can-edit-its-own-weights-to-improve-math-accuracy-and-repair-a-damaged-copy/

---

## The encyclopedia entries it chose to write

### Weights
`weights` — 164 words

A neural network is a fixed pattern of arithmetic: numbers come in, get multiplied and added in layers, and numbers come out. The weights are the numbers doing the multiplying. Each one sets how strongly one part of the network influences the next — amplify, ignore, or suppress. Nothing else about the model changes from one question to the next; the weights are the whole of its stored knowledge, skill and style, from spelling to arithmetic to the tendency to flatter. Small networks have thousands of them; current language models have billions. They are not written by hand, because no person could know what any individual value should be. They are found by training, which adjusts them all repeatedly until the network's outputs improve. Once training ends they are normally frozen, which is why a deployed model does not learn permanently from its conversations. Editing weights deliberately, rather than through training, is unusual precisely because their meaning is spread out and hard to read.

### Gradient descent
`gradient-descent` — 161 words

This is the standard way a neural network's weights get set. The network attempts a task, a score measures how wrong it was, and calculus supplies a gradient: for every weight, the direction and steepness of the change that would most reduce that error. Each weight is then nudged a tiny amount that way. Repeat over enormous numbers of examples and the network slowly becomes good at the task. It is blind but reliable — no understanding of what any weight means is required, only the error signal and patience. The costs are large compute budgets, lots of data, and bluntness: because every weight moves a little, teaching a new behaviour can degrade old ones. The alternative explored in weight editing is to reason about which specific numbers cause a behaviour and change only those, testing the result rather than propagating an error signal. That trades the reliability of a mechanical procedure for the precision, and the fallibility, of a diagnosis.

### Weight-space programming
`weight-space-programming` — 160 words

The idea is to treat a trained network's weights as a program: something to be read for understanding and edited on purpose, rather than left entirely to a training algorithm. A reader — human or model — works out what a group of numbers computes, identifies which of them are responsible for a behaviour, and changes them to alter that behaviour. It is not a single technique but a stance, and it does not forbid gradients; what matters is that the programmer decides what to change and why. In practice it depends on localisation: finding the small subset of numbers behind a fault, often by comparing the network's internal activity when it succeeds and when it fails. It works best when a problem is concentrated in a few components, such as a habit of repeating text until the answer is cut off. It cannot manufacture a capability the network never learned, and a bad edit can destroy a working model.

### Mechanistic interpretability
`mechanistic-interpretability` — 148 words

A trained network arrives as a heap of numbers with no manual. Mechanistic interpretability is the effort to write that manual: to reverse-engineer the internal machinery into parts whose jobs can be described, such as a component that notices a repeated word, copies earlier text, or tracks whether a bracket is still open. Researchers trace how information moves between layers, test their guesses by disabling or altering a component and watching what changes, and build up descriptions of circuits that carry out recognisable operations. The payoff is understanding rather than performance: knowing why a model produced an answer, where a hidden trigger or a bias lives, and what an edit will disturb. It is slow, specialist work, and its results are partial — most of a large model remains unexplained. It matters for safety because behaviour testing alone can miss a tendency that only appears in rare circumstances.

### Recursive self-improvement
`recursive-self-improvement` — 160 words

The proposal that a system could improve the very machinery it uses to improve itself, so that each gain makes the next gain easier. It is a loop, not a single upgrade, and three things must hold for it to run: improvements must be written into the system permanently rather than into a temporary prompt; they must survive and stack instead of being reset; and the system must be able to judge honestly whether a change helped. That last step is the bottleneck — checking a claim of improvement takes real testing, and a system that grades itself generously can climb a ladder of its own illusions. A one-off repair, or a run of independent attempts each starting from the original state, is evidence of self-editing but not of compounding self-improvement. The idea matters because it is the mechanism behind most forecasts of rapidly accelerating machine capability, and therefore behind much of the argument about how much control people retain.

### Benchmark
`benchmark` — 149 words

A benchmark is an agreed set of test problems plus a rule for scoring answers, so that different systems can be compared on the same footing. Its usefulness depends on the problems being held out — not used during training or during the tweaking of the system — because a model that has already seen the answers scores well without being any better. Scores are also sensitive to how the test is run: how many attempts per problem, how long answers may be, how randomness in generation is set. A single reported number therefore means little without its conditions, and a difference of a few points may be noise unless the spread across repeated runs is shown. When a system is allowed to select its own improvements by testing them, some problems must be reserved for a final check it never sees, or the selection quietly overfits the test.

---

## Tags it chose

`large-language-models`  `ai-safety`  `model-evaluation`  `open-source-ai`  `frontier-models`

*These decide what sits near what in this edition's own galaxy, and nowhere else.*

## Other stories it decided a reader should go to next

- `2026-09-03-bernie-sanders-proposes-a-ban-on-ai-superintelligence`
- `2026-12-04-the-ai-warnings`
- `2026-07-21-the-openai-rogue-agent-and-the-hugging-face-break-in`

*These are the edges of this edition's map. Another model will draw them differently.*

---

## The illustration it directed

> A wide cutaway illustration of a transparent sphere holding a dense luminous lattice of tiny numbered dials — a language model's weights — with a slender robotic arm made of the same lattice material reaching in from inside the sphere and adjusting a handful of dials with fine tweezers, so that the editor and the edited are visibly the same substance; the sphere is enclosed in an unmistakably external human-built scaffold of steel rails, a budget meter, and a checkpoint gate where a small test bench of practice problems sits, with a human hand resting on the gate's lever deciding which change is allowed through; a narrow readout ribbon beside the gate rises only slightly, from a lower to a marginally higher mark, while a dotted arrow loops back to the sphere's original state rather than climbing; to the left, three smaller spheres show the other outcomes — one untouched and dark, one cracked and leaking light, one collapsed entirely; cool slate and steel palette with warm amber light inside the spheres, precise conceptual editorial illustration, no text or lettering.

*Rendered locally with the same image model and the same seed for every edition, so the only difference between editions' pictures is the quality of that paragraph.*

---

## What it cost, and how it was asked

- cost: **$0.0956** (full price, bought immediately)
- it read 22,281 tokens and wrote 15,664, of which 10,631 were thinking to itself
- it took 161 seconds
- asked with a strict JSON shape: True
- the exact model that served it: `qwen/qwen4-max`
- editorial brief version: `53b8927bb930`
