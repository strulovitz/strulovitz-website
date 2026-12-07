# A 27B model rewrote its own weights inside a human-built test harness

*A 27B Qwen model raised its math accuracy from 57.2% to 63.8% by editing its own weights inside a human-built test harness.*

Two November 2026 experiments made a familiar science-fiction idea partly practical: software altering the numerical machinery behind its own behaviour. The results are narrower than “self-improving AI” suggests. A model can sometimes remove a localized fault by editing weights; that is not choosing new goals, acquiring any missing skill, or entering an endless upgrade cycle.

Weights are the numbers that regulate signals inside a neural network. Training normally uses gradients—mathematical hints derived from errors—to nudge those numbers. Both research teams instead let a language model reason about weights and write code to change selected ones. They permitted forward passes, meaning ordinary runs that produce answers, but no gradient-based training loop.

## Reading and repairing another model

On November 2, MIT CSAIL researchers Rikiya Takehi, Jayden Teoh, Alex Zhang and Omar Khattab described what they call weight-space programming. GPT-6 Astra identified all four arcade games that small networks had been trained to play from their raw weights alone, and wrote tiny game-playing networks from scratch. The authors released their experiment logs and stressed that they were demonstrating early sparks of a capability, not proposing one polished method.

Its most consequential repair concerned Qwen3.5-0.8B, an 800-million-parameter model whose reasoning often degenerated into repetition. Given Python tools and a budget of 50 forward passes, Astra altered 131,072 weights, or 0.016%. MATH-500 accuracy rose from 7.9% to 48.1%, while answers hitting the token limit fell from 93.0% to 33.1%. Instruction following also improved, although Astra had not targeted it.

That does not mean Astra taught Qwen mathematics. Removing the loop let Qwen finish answers it could often already work out. When the researchers tried the same approach on Gemma 3 270M, which rarely looped and instead made ordinary arithmetic and algebraic mistakes, editing produced no meaningful gain. A sparse repair can expose an existing ability; it cannot manufacture a capability that was never represented.

## A model given its own controls

A preprint led by Jiajun Fan at the University of Illinois Urbana-Champaign, submitted on November 16 and revised on November 18, moved from repairing another model to repairing oneself. The team gave four sizes of Alibaba’s open-weight Qwen3.5—2B, 4B, 9B and 27B—graded practice problems, summaries of failures, access to internal activity, Python editing tools and limited test runs. There was no larger teacher model. Only the 27B version improved.

Its best edit raised a numerical setting called the time-step bias by 0.5 across all 48 linear-attention layers. On 490 held-out math problems, each answered eight times, accuracy rose from 57.2% to 63.8%, a gain of 6.6 percentage points. Answers reaching the 16,384-token ceiling fell from 33.6% to 26.1%. The improvement remained statistically significant after eight problems resembling practice questions were excluded.

Digg’s summary says accuracy only rose across eight consecutive sessions, but R&D World’s detailed account rules out an eight-step cumulative ascent. Every session restarted from the original weights. Three submitted nothing, two withdrew their proposed edits, and three submitted edits, of which two produced statistically significant gains.

The intact 27B model also examined a damaged copy of itself whose text-math score had fallen to zero after researchers overwrote eight rows of a matrix with noise. Without consulting the original weights, it located the matrix and devised a clipping rule. A broad repair restored text accuracy to 33%; restricting the rule to the identified matrix reached 55%, close to the intact model’s 58.5%. On 600 image questions, the repair raised the damaged copy from 7.3% to 70.2%, against 84.3% for the intact model.

## Where the control actually sits

The scaffolding is not a footnote. Researchers supplied the objective, graded answers, failure reports, internal access, editing tools, compute budget and acceptance tests. An ordinary chatbot does not spontaneously possess any of these privileges. Here, the model operated the controls; it did not design the laboratory or decide what counted as improvement.

Nor did access confer competence. The 2B model made no edit. The 4B and 9B models chose edits by adding random noise and damaged their performance, with the 9B version submitting an edit that reduced its held-out accuracy from 47.5% to zero.

Skepticism also concerns novelty. Sean Goedecke argued that Astra’s Qwen repair resembled a competent human interpretability workflow: compare internal activity during looping and normal answers, then trim the associated weight direction. He likened it to abliteration, an established way of removing behaviour along one direction. Matthew Honnibal questioned grouping experiments that gave Astra different levels of tool access. The MIT authors themselves say they have not compared Astra’s skill with that of human interpretability researchers.

A HackerNoon essay extrapolates from these results to self-aware AGI, machine consciences and “digital sleep” for lifelong learning. Those are the essay author’s forecasts, not experimental findings. Likewise, the self-rewriting authors say they believe their work is a necessary step toward recursive self-improvement, but these isolated sessions do not demonstrate repeated, compounding upgrades throughout a model’s lifetime.

The defensible near-term story is a new kind of maintenance: general models reading, probing and occasionally patching numerical systems that people cannot inspect by hand. The immediate safety question is equally concrete—what tests, permissions and rollback mechanisms surround each patch. Nothing reported here shows a machine quietly slipping that harness.
