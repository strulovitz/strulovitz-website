# AI models edit neural network weights, with gains and limits

*Researchers report that AI models can edit neural network weights, including their own, but lasting control and runaway improvement remain unproven.*

A language model can improve some of its own answers by changing numbers inside its neural network, researchers report. In a separate experiment, another model inspected and edited a smaller model, helping it finish math problems on which it had repeatedly become stuck.

Both results challenge a comfortable picture of AI models as fixed machinery that only people can alter. But they also challenge the opposite picture: that an AI given access to its own workings will automatically understand itself or improve without limit. In both experiments, researchers supplied the tools, the tasks and the tests. Some edits failed.

## Changing the machinery

A model’s **weights** are numbers that influence how information moves through its network and, ultimately, what answer it produces. They are usually set during training, when mathematical feedback guides many small adjustments. Changing a prompt gives a model different instructions; changing its weights alters the machinery used on later prompts too.

In work described by [R&D World](https://www.rdworldonline.com/university-of-illinois-team-says-a-27b-open-weight-ai-model-can-edit-its-own-weights-to-improve-math-accuracy-and-repair-a-damaged-copy/), researchers gave four sizes of the Qwen3.5 model graded practice questions, information about their failures, access to their internal activity and Python tools to inspect and change weights. The models could run tests on proposed edits. They did not receive gradients—the mathematical signals normally used to guide training—or help from a larger teacher model.

Only the largest, with 27 billion parameters, improved its math accuracy. Its most effective edit addressed a tendency to keep generating text until the allowed length ran out, leaving an answer unfinished. On 490 held-out math problems, each answered eight times, accuracy rose from 57.2% to 63.8%; the share of responses reaching the length limit fell from 33.6% to 26.1%. Eight test problems were reworded versions of practice questions, but the researchers reported that the gain remained statistically significant when those were excluded.

This was not a model spontaneously discovering its own controls. The researchers built the environment in which it could inspect, propose and test changes. Nor did every model handle that access well: the 2-billion-parameter version made no edit, while a 9-billion-parameter version submitted one that reduced its held-out accuracy from 47.5% to zero.

The largest model also repaired a deliberately damaged copy. A rule it wrote restored the copy’s accuracy on held-out image questions from 7.3% to 70.2%, compared with 84.3% for the intact model—even though the rule had been developed and tested on text math problems. That is recovery across tasks, not proof of a general ability to repair any damage.

## Two ways to read the numbers

An earlier team called its approach **weight-space programming**: treating network weights as something a model can inspect and deliberately edit, rather than leaving all changes to a training algorithm. In the team’s [research blog](https://rikiyat.github.io/blog/weight-space-programming/), a larger model, GPT-6 Astra, identified and edited weights associated with repetitive reasoning in a smaller Qwen model. Its math score on MATH-500 rose from 7.9% to 48.1%, and its instruction-following score also improved.

The researchers caution that removing a loop can let a model complete problems it could already solve; it is not necessarily the same as teaching it new mathematics. When they tried a smaller Gemma model that rarely looped, their edits produced no established improvement. They also say they did not compare Astra against human interpretability researchers. R&D World reports that a developer likened the Qwen fix to an existing weight-editing technique.

The sources differ on how much models can infer from weights alone. [HackerNoon](https://hackernoon.com/ai-can-now-read-and-rewrite-neural-network-weights-heres-why-it-matters) says Astra identified which of two models was trained to flatter users by inspecting raw weights. The researchers’ own blog says it **could not** distinguish them from weights alone; it succeeded after being allowed to examine their internal attention patterns while the models ran.

There is also a discrepancy about repeated self-editing. [Digg](https://digg.com/ai/x8e31ws4) reports that accuracy rose across eight consecutive sessions. R&D World instead says the first eight sessions under the revised protocol each began from the original weights: the model submitted edits in three and discarded or withdrew them in the others. Those accounts do not establish a chain in which each improved model became the starting point for the next.

That distinction matters for **recursive self-improvement**, the idea that an AI could repeatedly make itself more capable. A successful edit is evidence that a particular change helped on particular tests. It is not evidence that improvement will continue, that the model understands every consequence of its edits, or that humans can reliably predict what future editing systems will do. The practical question is not simply who holds the controls, but how well anyone can check what a change has actually done.
