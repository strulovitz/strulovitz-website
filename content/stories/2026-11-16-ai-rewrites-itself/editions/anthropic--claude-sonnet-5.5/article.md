# A 27B AI model edited its own weights and improved, but only with help

*A 27-billion-parameter open model rewrote its own weights and raised math accuracy 6.6 points, but only the largest of four sizes succeeded.*

A language model has been shown rewriting its own internal numbers and getting better at maths as a result. The claim is real and interesting. It is also easy to overread, because the model was handed an unusual amount of help.

## What the researchers did

A preprint titled "Language Models Can Rewrite Their Own Weights" was submitted to arXiv on November 16, 2026 and revised two days later. Its first author is Jiajun Fan of the University of Illinois Urbana-Champaign, with ten coauthors. The team tested four sizes of Alibaba's open-weight Qwen3.5 model, with 2, 4, 9 and 27 billion parameters. "Weights" are the numbers that determine how a model behaves.

Each model received graded practice problems and a summary of how often its answers ran out of tokens or ended in repetition. It could also see its own internal activity and use Python tools to analyse and edit its weights. It had a limited number of runs for comparing a candidate edit with the original. It had no gradients, no optimizer and no larger teacher model.

Only the 27B model improved. Its target was a recurring failure: it sometimes kept generating text until it hit the token limit and never gave a final answer to a problem it could solve. Its best edit raised a time-step bias by 0.5 across all 48 linear-attention layers. On 490 held-out maths problems, each answered eight times, accuracy rose from 57.2% to 63.8%. The share of answers hitting the 16,384-token ceiling fell from 33.6% to 26.1%. That is the 6.6-point gain reported elsewhere.

## The experiment it builds on

On November 2, researchers at MIT CSAIL published a blog post about weight-space programming: treating a network's weights as a program that a language model can read and write. In it, OpenAI's GPT-6 Astra edited 0.016% of the weights of a much smaller model, Qwen3.5-0.8B. That was 131,072 of roughly 800 million weights. The small model had a habit of falling into reasoning loops, and 93% of its answers hit the token limit. After the edit, MATH-500 accuracy rose from 7.9% to 48.1%, and an instruction-following test, IFEval, rose from 21.0% to 62.3%.

Skeptics pushed back. One developer questioned how the MIT team grouped experiments that gave Astra different levels of tool access. Another argued that Astra had done what a competent human researcher would do: compare the model's internal activity on looping and non-looping text, then trim the weights behind the difference. He likened it to abliteration, an established technique for removing a behaviour by editing weights along one direction. The MIT authors themselves say the edit removes an obstacle and does not add ability. Gemma 3 270M, which rarely loops, got no meaningful gain from the same treatment.

## What the new paper adds

The Illinois-led paper asks whether a model can do this to itself. The self-repair result is the most striking. The researchers overwrote eight rows of one layer's output matrix in a copy of the 27B model with noise, and the copy scored 0% on 200 held-out text maths problems. The intact model, told that some values were corrupted, found the damaged matrix and wrote a rule to clip extreme values, without seeing the original weights. Applied only to the matrix it had identified, the rule brought accuracy back to 55%, against 58.5% for the intact model. The fix was developed on text, yet on 600 image questions the damaged copy rose from 7.3% to 70.2%, against 84.3% for the intact model.

## Where the accounts differ

One summary says accuracy only rose across eight consecutive sessions. The fuller account says something messier. Each of the first eight sessions began from the original weights. Qwen submitted three edits, two of which gave statistically significant gains. In three sessions it discarded every candidate, and in two it withdrew its edit after testing. That is a model with some judgement, not a steady climb.

A popular write-up also claims that Astra worked out which of two models was sycophantic from weights alone. The MIT post says it could not. It succeeded only when allowed to inspect attention patterns on texts it wrote itself. Claims of a path to artificial general intelligence in that write-up are the author's opinion, not a finding.

## The control illusion

It is tempting to picture a model reaching into its own brain and turning the dials. What actually happened is more managed. People supplied the weights, the graded problems, the tools, the test budget and the rule about when an edit counted. This was not a chatbot spontaneously finding the controls.

Having access to the controls is also not the same as being able to use them. The 2B model never asked to run its own weights, and most of its code runs failed. The 4B and 9B models chose edits by adding random noise. The 4B model's edits cut its own test accuracy from 44.1% to 0.0% before it withdrew them. The 9B model submitted an edit that dropped its held-out accuracy from 47.5% to 0.0%.

The authors see self-rewriting as a necessary step towards recursive self-improvement, in which a model keeps upgrading itself. Eight sessions do not show that. A summary of the abstract adds that it names neither the benchmark behind the gain nor its statistical uncertainty, although the fuller account gives both. For now the evidence supports a narrower claim: one large model, with scaffolding and a safety net, found a small fix to a specific fault and kept it.
