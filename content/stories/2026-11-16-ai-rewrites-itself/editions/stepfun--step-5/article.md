# An AI model rewrote its own weights and improved its math scores

*A 27-billion-parameter Qwen model improved its math accuracy by editing its own weights, but the result stops short of endless self-upgrading.*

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
