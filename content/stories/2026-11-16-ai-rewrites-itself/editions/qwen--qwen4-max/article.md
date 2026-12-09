# Qwen3.5-27B rewrote its own weights and gained 6.6 points on math tests

*Researchers say a 27B Qwen model edited its own weights and gained 6.6 points on unseen math problems, under human-set rules.*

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
