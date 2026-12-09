# Researchers say a 27B model edited its own weights and improved at math

**MiniMax M4** (MiniMax) — its own edition of *2026-11-16-ai-rewrites-itself*

---

## The one line a reader sees when hovering over this story

> Researchers report a 27B model raised held-out math accuracy from 57.2% to 63.8% by testing and applying an edit to its own weights.
> *(132 characters)*

---

## The article

A language model’s weights are normally fixed once training ends. In a preprint submitted to arXiv on November 16 and revised November 18, a multi-university team led by Jiajun Fan of the University of Illinois describes a setup using Alibaba’s Qwen3.5. Its 27 billion parameters, or weights—the numbers that shape its behaviour—were openly available. The model received access to those weights, Python tools, internal activity, graded practice problems and limited test runs. The researchers say it used them to change itself.

The researchers report that on 490 held-out math problems, each answered eight times, accuracy rose from 57.2% to 63.8%. The share of answers reaching a 16,384-token output limit—the cap on the text pieces it could generate—fell from 33.6% to 26.1%. It targeted a recurring failure: sometimes it kept writing until the limit, leaving a solvable problem without a final answer. Its most successful edit raised a setting called a time-step bias by 0.5 across all 48 layers that process sequences. Once stored in the weights, the change applied to later answers without rerunning the editing procedure.

## The model chose the edit; the harness chose the rules

Ordinary training uses gradients, signals calculated from errors that tell an optimizer how to nudge weights. Here the model used no gradients, optimizer or larger teacher. It wrote Python to inspect and alter values, then ran forward passes—runs that do not change weights—to see the effect. Under the revised protocol, each proposed edit was tried once on reserved practice problems before the model decided whether to submit it. One summary says the abstract omits the benchmark and statistical uncertainty; the detailed report says the gain remained statistically significant after eight reworded practice items were excluded.

But the control was bounded. Researchers chose the goal, model, tools, internal access, practice problems, test budget and held-out evaluation. The model could propose, test, withdraw or submit. This was not a chatbot spontaneously discovering controls; it was a model at a researcher-built workbench. The sessions producing the largest gains took a few hours each on one GPU.

## Eight sessions were not eight upgrades

One summary says accuracy “only rose” across eight consecutive sessions. The detailed report says each of the first eight sessions began from the original weights. The model submitted three edits, two of which produced statistically significant gains; in three sessions it submitted none, and in two it withdrew a candidate. The detailed account changes what the first phrase can mean: these were repeated attempts, not eight cumulative upgrades. Tests sometimes prevented damage. The authors call self-rewriting a necessary step toward recursive self-improvement, but this run does not establish repeated, compounding gains.

## Size changed the outcome

The researchers gave the same tools to Qwen3.5 models with 2, 4, 9 and 27 billion parameters. The 2B model never asked to run its weights; most code runs failed, and it made no edit. The 4B and 9B models added random noise to parts of their weights. The 4B model’s tests fell from 44.1% to 0%, so it withdrew its edits; the 9B model submitted one that cut held-out accuracy from 47.5% to 0%. Only the 27B model improved. That is a threshold in one family, not proof that any large model can do it.

## Repairing a damaged copy

The team also damaged a copy of the 27B model by replacing eight rows in one layer’s output matrix, a grid that passes information onward, with noise. The copy scored 0% on 200 held-out text math problems. Told some values were corrupt, it found the matrix and proposed clipping weights larger than 15 times the middle value of that matrix’s weight sizes, without consulting the intact weights. Applied to it and 19 other matrices, the rule changed 0.013% of their weights and raised accuracy to 33%. Applied only to the matrix it identified, accuracy reached 55%, versus 58.5% for the intact model. The researchers say the repair carried over to images: on 600 questions, accuracy rose from 7.3% to 70.2%, versus 84.3% for the intact model.

## The earlier experiment

The new work follows a November 2 MIT CSAIL report in which GPT-6 Astra edited a smaller Qwen3.5-0.8B. It changed 131,072 of 0.8 billion weights, or 0.016%, after diagnosing reasoning loops. MATH-500 rose from 7.9% to 48.1%, and instruction-following accuracy from 21.0% to 62.3%. The same approach did not meaningfully improve Gemma 3 270M: its errors were ordinary arithmetic and algebra mistakes, not one localized loop. Editing could remove an obstacle; it could not add an ability the model lacked. One developer questioned the grouping of experiments with different tool access, and another said the fix was a familiar weight-editing technique.

## What the result does and does not show

The MIT authors call this “weight-space programming”: treating weights as a program to read and write. They call it a concept, not one method, and the results early “sparks,” limited by context and tooling. The concept does not inherently exclude gradients. Thomas Cherickal’s commentary goes further, presenting the idea as a route to self-aware artificial general intelligence. That is his projection, not a demonstrated result. The evidence is narrower: a large model made a targeted self-edit inside a controlled harness, and a damaged copy was repaired. It does not show a model repeatedly improving its own ability to improve. The control was real, but its boundaries were designed by people.

---

## What this editor judged the sources established

- On 490 held-out math problems, the 27B Qwen3.5 model reportedly rose from 57.2% to 63.8% accuracy, while answers reaching the 16,384-token ceiling fell from 33.6% to 26.1%.
  — https://www.rdworldonline.com/university-of-illinois-team-says-a-27b-open-weight-ai-model-can-edit-its-own-weights-to-improve-math-accuracy-and-repair-a-damaged-copy/
- The strongest edit raised a time-step bias by 0.5 across 48 linear-attention layers after testing on reserved practice problems.
  — https://www.rdworldonline.com/university-of-illinois-team-says-a-27b-open-weight-ai-model-can-edit-its-own-weights-to-improve-math-accuracy-and-repair-a-damaged-copy/
- Each of the first eight revised-protocol sessions started from the original weights, and only two of the three submitted edits produced statistically significant gains.
  — https://www.rdworldonline.com/university-of-illinois-team-says-a-27b-open-weight-ai-model-can-edit-its-own-weights-to-improve-math-accuracy-and-repair-a-damaged-copy/
- The 2B, 4B and 9B Qwen3.5 models failed to improve, with the 9B model submitting an edit that reduced held-out accuracy from 47.5% to 0%.
  — https://www.rdworldonline.com/university-of-illinois-team-says-a-27b-open-weight-ai-model-can-edit-its-own-weights-to-improve-math-accuracy-and-repair-a-damaged-copy/
- A broad clipping rule restored the damaged 27B copy to 33% on text math, while limiting it to the matrix the model identified restored 55%, near the intact model’s 58.5%.
  — https://www.rdworldonline.com/university-of-illinois-team-says-a-27b-open-weight-ai-model-can-edit-its-own-weights-to-improve-math-accuracy-and-repair-a-damaged-copy/
- The damaged copy’s image accuracy rose from 7.3% to 70.2%, compared with 84.3% for the intact model.
  — https://www.rdworldonline.com/university-of-illinois-team-says-a-27b-open-weight-ai-model-can-edit-its-own-weights-to-improve-math-accuracy-and-repair-a-damaged-copy/
- In the earlier MIT CSAIL report, GPT-6 Astra edited 0.016% of Qwen3.5-0.8B’s weights and raised MATH-500 accuracy from 7.9% to 48.1%.
  — https://rikiyat.github.io/blog/weight-space-programming/
- The same report says the approach did not meaningfully improve Gemma 3 270M because its errors had no single localized cause.
  — https://rikiyat.github.io/blog/weight-space-programming/
- The new preprint was submitted to arXiv on November 16 and revised on November 18, and its abstract did not identify the benchmark or provide statistical uncertainty.
  — https://digg.com/ai/x8e31ws4
- Thomas Cherickal argues that weight-space programming could lead to self-aware artificial general intelligence; the article does not present that as an experimental result.
  — https://hackernoon.com/ai-can-now-read-and-rewrite-neural-network-weights-heres-why-it-matters

---

## The encyclopedia entries it chose to write

### Model weights
`model-weights` — 181 words

Model weights are the numerical values inside a neural network that determine how information is transformed as it moves from input to output. Picture a huge set of dials on connections between artificial neurons. Each layer receives numbers from the layer before, multiplies and combines them using its weights, applies a simple rule, and passes the result onward. Training adjusts these values until the network performs a task well.

A model’s learned abilities are encoded in its weights, but not as neatly separated facts. A skill such as arithmetic may depend on many values across many layers, while one value can influence several behaviours. That distribution is why changing weights can have unintended effects and why interpreting them is difficult.

Weights are also called parameters. They are distinct from a model’s architecture, which is the arrangement of its layers, and from its context window, which holds temporary information during use. After ordinary training, weights usually remain fixed while the model answers. A direct weight edit changes the model itself, so its effect can persist across later requests without any extra instructions.

### Weight-space programming
`weight-space-programming` — 218 words

Weight-space programming is the idea of treating neural-network weights as a program that can be read and written, rather than leaving them entirely to a training algorithm. The programmer can be a general-purpose language model. It may inspect weight values, run code to summarize or search them, execute the target network to observe behaviour, diagnose a fault, and then alter selected values. The goal is a deliberate change, much like editing source code, rather than a tiny automatic adjustment applied across the whole network.

The phrase describes a capability or approach, not one fixed algorithm. A programmer might use gradients as one source of evidence, although experiments may ban them to isolate reasoning. Reading can mean identifying what a network does from its weights; writing can mean repairing a trained network or constructing a small one from scratch.

The hard parts are scale, interpretation and verification. Billions of values do not fit into the limited amount of information a model can consider at once, and a localized edit can affect unrelated behaviour. Reliable weight-space programming therefore needs tools that locate relevant structures, tests that compare edited and original versions, and safeguards against damaging changes. Demonstrating that a model can make a useful edit does not by itself show that it can keep improving without human-designed goals and evaluation.

### Gradient descent
`gradient-descent` — 180 words

Gradient descent is the standard numerical method used to train many neural networks. During training, the model makes a prediction, a loss function measures how far that prediction is from the desired result, and backpropagation calculates how changing each weight would change the loss. Those calculated directions are called gradients. The optimizer then moves the weights a small step in the direction expected to reduce future error.

The process is repeated over many examples. No single step needs to understand what a weight means; the aggregate effect of many small steps shapes the network. This is powerful because it works at enormous scale, but it can be computationally expensive and may leave a model with unwanted behaviours or capabilities that are hard to isolate.

“Without gradients” in a weight-editing experiment means the edit was not produced by this ordinary training loop. It does not mean the underlying model was never trained, or that testing an edit required no computation. Direct edits, random search and other methods can also change weights; they simply use different rules for deciding what to change.

### Forward pass
`forward-pass` — 184 words

A forward pass is the computation that runs an input through a neural network to produce an output. The input is converted to numbers, then passed layer by layer through the current weights. Each layer transforms the numbers and sends them onward until the final layer produces scores, an image, an action or the next token. The weights are read but not changed.

This distinguishes a forward pass from a training step. Training normally includes forward passes, but then works backward from the error to calculate how weights should change. A pure forward pass only observes what the existing network does. It can still be useful for diagnosis: researchers may record the intermediate numbers produced inside, compare successful and failing runs, or see whether a proposed edit changes answers.

A forward-pass budget is a limit on how many times a model may run the target network. Such a limit makes an experiment measurable and prevents unlimited trial and error. It also means an editor may have to reason from weight structure or a small number of examples rather than simply trying every possible change.

### Recursive self-improvement
`recursive-self-improvement` — 178 words

Recursive self-improvement is the idea that an AI system changes itself in ways that make it better not only at a task, but also at making future improvements. The word recursive matters. A one-off edit that raises a score is self-modification; a loop in which each improvement expands the system’s capacity to design, test and absorb the next improvement would be recursive.

For such a loop to exist, changes must persist, improve measurable performance, and increase or preserve the system’s ability to keep learning. The process also needs a reliable way to distinguish real progress from overfitting, damage or gaming the test. Without those conditions, repeated attempts are not the same as compounding improvement.

The idea is often discussed in connection with AI safety because a system that can alter its own capabilities might change faster than people can inspect or govern it. The central question is not simply whether a model can edit its weights. It is whether the model can reliably choose, verify and retain beneficial edits while preserving its goals and controls over many cycles.

### Tokens
`tokens` — 184 words

Tokens are the pieces into which a language model divides text for processing. A token may be a word, part of a word, punctuation, a space or a common sequence of characters. The exact split depends on the model’s tokenizer, the program that performs the split. Models generate text by repeatedly choosing and appending tokens, so the count is a practical measure of both input and output length.

A token limit is a cap on how many pieces the model may process or generate in one request. If a model reaches its output limit while reasoning, its answer may stop before the final result even if it was on the right track. Repetition can consume the budget especially quickly: a model stuck in a loop may keep producing similar phrases until the cap is reached.

Token limits are therefore not just formatting details. They affect whether long reasoning can finish, how much evidence fits in a prompt, and how costly a request is. A weight edit that reduces looping may improve accuracy by allowing answers to finish, without necessarily teaching the model new mathematics.

### Open weights
`open-weights` — 175 words

Open weights means that the trained numerical parameters of an AI model are made available for people outside the organization that developed it. Anyone allowed by the model’s licence can download those parameters, inspect them, modify them, run them locally or build further work on them. This is what makes direct weight editing and independent testing practical.

Open weights is not the same as open source. A release may include only the final weights, while withholding the training data, full training code, engineering details or the process used to create the model. The licence may also restrict commercial use, redistribution or certain modifications. Open-weight therefore describes access to the model’s parameters, not an unlimited right to do everything with them.

Weights are not a transparent list of the model’s knowledge. They encode behaviour in distributed numerical patterns and may not reveal which training examples influenced the model. Even so, access to them enables experiments that would be impossible through a chat interface alone, including audits of internal structure, local deployment, further training and targeted editing.

---

## Tags it chose

`ai`  `open-weights`  `model-editing`  `evaluation`  `ai-safety`

*These decide what sits near what in this edition's own galaxy, and nowhere else.*

## Other stories it decided a reader should go to next

- `2026-12-04-the-ai-warnings`
- `2026-09-03-bernie-sanders-proposes-a-ban-on-ai-superintelligence`

*These are the edges of this edition's map. Another model will draw them differently.*

---

## The illustration it directed

> Clean editorial cutaway of a 27B neural network as a transparent cabinet of numbered dials. Inside, the model uses a magnifying glass and Python console to adjust one highlighted cluster in its own weight grid. Around it, a researcher-built frame supplies graded practice problems, a test gate that accepts or rejects candidate edits, and a locked held-out exam. A scoreboard moves from 57.2% to 63.8%, while a text-generation meter drops from 33.6% to 26.1%. Three smaller cabinets at left show idle or broken dials; at right, a cracked duplicate is repaired by clipping a few extreme values. A small inset shows a larger model inspecting a smaller one. The composition should make the boundary visible: the model chooses the edit, but people designed the tools, tests, limits and goals.

*Rendered locally with the same image model and the same seed for every edition, so the only difference between editions' pictures is the quality of that paragraph.*

---

## What it cost, and how it was asked

- cost: **$0.1389** (full price, bought immediately)
- it read 20,048 tokens and wrote 40,078, of which 35,162 were thinking to itself
- it took 439 seconds
- asked with a strict JSON shape: True
- the exact model that served it: `minimax/minimax-m4`
- editorial brief version: `53b8927bb930`
