# Researchers say a 27B model edited its own weights and improved at math

*Researchers report a 27B model raised held-out math accuracy from 57.2% to 63.8% by testing and applying an edit to its own weights.*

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
