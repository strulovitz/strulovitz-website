# An AI model rewrote its own weights and improved its math scores

**Step 5** (StepFun) — its own edition of *2026-11-16-ai-rewrites-itself*

---

## The one line a reader sees when hovering over this story

> A 27-billion-parameter Qwen model improved its math accuracy by editing its own weights, but the result stops short of endless self-upgrading.
> *(142 characters)*

---

## The article

## A model given the controls

A language model has changed the numbers inside itself and performed better afterwards. Researchers report that a 27-billion-parameter version of Alibaba’s Qwen3.5 inspected its own internal settings, diagnosed a recurring failure in its answers and wrote Python code to alter them. On held-out maths problems, its accuracy rose from 57.2% to 63.8%.

That is a striking demonstration of self-rewriting, but it is not a machine silently deciding to upgrade itself. People built the testing setup, gave the model tools and access to its internal workings, and let it propose changes. The question was whether the model could work out which changes to make.

The findings come from a preprint, “Language Models Can Rewrite Its Own Weights,” led by Jiajun Fan of the University of Illinois Urbana-Champaign. It is early research, not a settled result. Still, it moves the idea of AI self-modification from speculation to an experiment with numbers attached.

## What actually changed

An AI model’s weights are the numerical settings that determine how it processes information. Training normally adjusts them using gradients: signals that tell the system whether a small change would reduce errors. Here, the researchers did not use gradients or an optimizer to train the model during the experiment. Instead, Qwen used code to inspect its weights and change selected values directly. Running the model to test an answer still required computation.

The smaller models mattered because they show why these results need careful reading. The researchers tested Qwen sizes with 2 billion, 4 billion, 9 billion and 27 billion parameters. Only the largest improved. The 2 billion model made no edit; the 4 billion and 9 billion models chose edits by adding random noise. Those edits wrecked performance. All four received the same basic tools.

The largest model first targeted a familiar failure: answers that kept generating text until they hit the token ceiling, never finishing with a solution. Its best edit raised a setting called the time-step bias by 0.5 across all 48 linear-attention layers. The share of answers reaching the 16,384-token limit fell from 33.6% to 26.1%. Much of the gain, then, came from helping the model finish reasoning it might already have been capable of.

The researchers also tested a repaired protocol in which each proposed edit was tried once on reserved practice problems before the model decided whether to submit it. Under the original protocol, without that check, the model made a more surgical comparison between answers that finished and those that ran out of tokens, then adjusted two weight matrices. That edit raised accuracy from 57.2% to 58.3%—smaller, but reported as statistically significant.

## Repair is not invention

In a separate experiment, the intact model received a damaged copy of itself. The researchers had overwritten eight rows of one layer’s output matrix with noise, leaving it with 0% accuracy on 200 held-out text maths problems. The damaged copy scored 7.3% across 600 image questions drawn from six benchmarks.

Qwen located the damaged matrix and wrote a rule to clip extreme values, without seeing the original weights. Applied only to the matrix it identified, the repair restored accuracy to 55%, close to the intact model’s 58.5% on those text problems. Applied more broadly, the same rule lifted image accuracy to 70.2%, against 84.3% for the intact model. Here, at least, an edit developed on text maths generalized to another kind of task.

This followed an earlier experiment reported by MIT CSAIL researchers on November 2. There, GPT-6 Astra edited a much smaller Qwen model, Qwen3.5-0.8B, changing 0.016% of its weights. Its MATH-500 score rose from 7.9% to 48.1%, while instruction-following performance also improved. The MIT team explicitly cautioned that fixing reasoning loops was not the same as teaching mathematics: the edit let the model complete answers it could already work out. Astra could not improve Gemma 3 270M, whose errors lacked a single trouble spot to remove.

## The limits of the control illusion

Neither experiment establishes an infinite upgrade loop. Fan’s paper reports improvements across eight consecutive sessions under the revised protocol, but each began from the original weights; it does not show one model improving indefinitely. The preprint’s abstract also does not identify the benchmark behind its reported 6.6-point gain or provide statistical uncertainty, according to Digg’s account. The larger account in Research World gives more detail, including held-out tests, but the underlying work remains a preprint.

The MIT researchers stress that “Weight-Space Programming” names a concept, not a general method, and report early results with limitations in context length and testing setups. Other researchers have questioned how the MIT experiments grouped different levels of tool access; Sean Goedecke likened the Qwen repair to abliteration, an existing way of removing a behavior by editing weights along a direction. That is a dispute about novelty and framing, not a denial that the scores changed.

The real advance is narrower than an AI taking control of its own destiny. A model can sometimes diagnose a specific defect and alter the settings behind it. Choosing the defect, supplying the tests and deciding what counts as better remain human responsibilities. Having the controls is not the same as knowing where they lead.

---

## What this editor judged the sources established

- MIT CSAIL researchers report that GPT-6 Astra identified games from raw network weights and wrote small game-playing networks without training loops.
  — https://rikiyat.github.io/blog/weight-space-programming/
- Astra’s edit of 0.016% of Qwen3.5-0.8B’s weights raised MATH-500 accuracy from 7.9% to 48.1% without gradients.
  — https://rikiyat.github.io/blog/weight-space-programming/
- A separate preprint led by Jiajun Fan reports that a 27B Qwen3.5 model improved held-out math accuracy from 57.2% to 63.8% by editing its own weights.
  — https://www.rdworldonline.com/university-of-illinois-team-says-a-27b-open-weight-ai-model-can-edit-its-own-weights-to-improve-math-accuracy-and-repair-a-damaged-copy/
- Qwen3.5’s image accuracy after repair reached 70.2%, compared with 84.3% for the intact 27B model and 7.3% for the damaged copy.
  — https://www.rdworldonline.com/university-of-illinois-team-says-a-27b-open-weight-ai-model-can-edit-its-own-weights-to-improve-math-accuracy-and-repair-a-damaged-copy/
- A preprint report notes a 6.6-point accuracy gain but cautions that the abstract omits the benchmark’s identity and statistical uncertainty.
  — https://digg.com/ai/x8e31ws4
- Thomas Cherickal argues that direct reading and editing of weights opens possibilities for auditing, repair and recursive improvement, while acknowledging that targeted edits cannot create missing capabilities.
  — https://hackernoon.com/ai-can-now-read-and-rewrite-neural-network-weights-heres-why-it-matters

---

## The encyclopedia entries it chose to write

### Weight-space programming
`weight-space-programming` — 153 words

Weight-space programming means treating a neural network’s numerical settings as something that can be read and written directly, rather than changed only through conventional training. The weights determine how the network transforms inputs into outputs. A programmer can inspect them to infer what a network does, or alter selected values to change its behavior. A language model may do this by writing and running code, using tests of the network to compare candidate changes. This differs from ordinary training, where an optimizer follows gradient signals to adjust many values automatically. Direct editing can target a localized defect, such as a component driving repetitive answers. It does not follow that arbitrary abilities can be installed: an edit may remove an obstacle to an existing capability but cannot guarantee knowledge or skills the network never acquired. The MIT researchers who named the concept describe it as an emerging idea, not one universally applicable editing method.

### Self-rewriting
`self-rewriting` — 145 words

Self-rewriting is a process in which an AI system changes the parameters that govern its own computation. Instead of producing only an answer or a program in the outside world, it produces a modification to its internal numerical settings and then uses the modified system. The important distinction is between authority and control: being allowed to alter its weights does not mean a model chose to do so or understood the consequences. In reported experiments, researchers supplied the model with weights, Python tools, practice problems and a limited ability to test candidate edits. Self-rewriting can include diagnosing a failure, proposing a change, checking it and deciding whether to keep it. A one-time repair is also different from recursive self-improvement, where repeated upgrades build on earlier ones. Evidence of self-rewriting establishes a capability to make some persistent internal changes, not an open-ended capacity to keep improving.

### Gradient-free editing
`gradient-free-editing` — 149 words

Gradient-free editing changes a neural network without using gradients, the mathematical signals that normally guide training by showing how small parameter adjustments would increase or decrease an error. This does not mean there is no learning history behind the model, and it does not mean computation is unnecessary. The original network may already have been trained. During editing, the model can be run on test problems to find weaknesses, and candidate changes can be checked against practice answers. The programmer instead reasons about the weights or uses comparisons between successful and failed behavior to decide what to alter. In the Qwen self-rewriting experiment, one approach contrasted internal activity in answers that finished with activity in answers that hit the token limit, then adjusted weights associated with the difference. Gradient-free editing offers a different route for targeted repairs, but removing a defect and teaching a new capability are not interchangeable.

---

## Tags it chose

`ai-models`  `large-language-models`  `ai-safety`  `open-weights`  `benchmarks`  `artificial-intelligence`

*These decide what sits near what in this edition's own galaxy, and nowhere else.*

## Other stories it decided a reader should go to next

- `2026-11-20-ai-proves-riemann-hypothesis`
- `2026-07-21-the-openai-rogue-agent-and-the-hugging-face-break-in`
- `2026-09-03-bernie-sanders-proposes-a-ban-on-ai-superintelligence`

*These are the edges of this edition's map. Another model will draw them differently.*

---

## The illustration it directed

> A single large illustration of a 27-billion-parameter language model represented as a transparent tiered machine, its interior filled with dense shelves of numerical dials and pathtraced circuits. The machine holds a small Python-style control tablet in one mechanical arm and uses a fine probe with the other to adjust one glowing connection inside its own top tier. To the left, a back-and-forth loop of text curls toward an open ceiling labeled by a simple horizontal stop line with the number 16,384, obstructing completion; toward the right, after the edit, the text travels cleanly to an answer symbol. A reserved stack of practice cards feeds a small testing gate that accepts one edit and rejects another. Below, three smaller versions of the machine sit inactive, while the largest machine remains active. A separate transparent copy on the lower right has one noisy block clipped and restored, with both a mathematical fraction and a simple landscape image on adjacent test cards, suggesting the repair carried from text to images. Keep the mood investigatory and bounded: no robots taking over, no halo of unlimited power, no red danger glow.

*Rendered locally with the same image model and the same seed for every edition, so the only difference between editions' pictures is the quality of that paragraph.*

---

## What it cost, and how it was asked

- cost: **$0.0280** (full price, bought immediately)
- it read 20,203 tokens and wrote 2,885
- it took 13 seconds
- asked with a strict JSON shape: True
- the exact model that served it: `stepfun/step-5`
- editorial brief version: `53b8927bb930`
