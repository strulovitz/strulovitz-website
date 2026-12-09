# AI-assisted Riemann proof is checked, but the $1m prize is undecided

**Step 5** (StepFun) — its own edition of *2026-11-20-ai-proves-riemann-hypothesis*

---

## The one line a reader sees when hovering over this story

> A Levent Alpöge–Claude proof of the Riemann hypothesis passed rapid computer checks, yet its human explanation and prize eligibility remain unsettled.
> *(150 characters)*

---

## The article

## The announcement

On 20 November, Anthropic mathematician Levent Alpöge announced that he and the company’s AI model Claude had proved the Riemann hypothesis, one of mathematics’ most famous unsolved problems. The claim arrived with an unusual form of evidence: a four-page document called a “Remark” linked to 14 files containing about 17.4 million lines of code in Lean, a programming language used to check mathematical proofs.

Lean is important here. A conventional proof asks other mathematicians to follow an argument and decide whether each step holds. A formal proof breaks that argument into small steps that software can check. Within 48 hours, independent mathematicians had unpacked the files, confirmed that the statement being proved was the recognised Riemann hypothesis rather than a substitute, and run the proof through the standard checker and several alternatives. Dozens of mathematicians repeated the verification.

“As much as we can ever be sure of anything, the Riemann hypothesis is correct,” Vanderbilt University mathematician Dan Margalit told IEEE Spectrum. Yet he and others drew a distinction between establishing that a statement is true and producing an argument people can understand.

## Why the problem mattered

The hypothesis concerns prime numbers: whole numbers greater than 1 divisible only by themselves and 1. Primes are the multiplicative building blocks of arithmetic, but their positions along the number line can look irregular. Riemann connected that irregularity to a function called the zeta function. His hypothesis says all of its non-trivial zeros—points where its value is zero—lie on one straight line. If true, that constrains how primes are distributed.

Riemann proposed the hypothesis in 1859. It later became one of the Clay Mathematics Institute’s seven Millennium Prize Problems, each carrying a $1 million award. Mathematical work relevant to the problem also matters to cryptography and computer science.

The result is striking partly because many mathematicians already expected the hypothesis to be true. Scientific American’s Peter Hall recalled that roughly 10 trillion solutions of the zeta function had been checked and satisfied it. The missing achievement was not another calculation of that kind, but a proof covering every case, along with techniques that might illuminate much more number theory.

## Where the human account is

That explanation is the sticking point. The machine-readable proof has been checked, but Alpöge’s natural-language account has not been released, Hall reported. Hall also described an unreliable episode over its length: Alpöge first said it ran beyond 250,000 pages, then called that figure a joke on X.

Some experts think genuine human understanding could take months or years. It is not merely a matter of translating the code word by word. They want to know which ideas carry the proof and whether those ideas can be reused elsewhere.

There are signs of progress. IEEE Spectrum reported that Anthropic researcher Luke Sernau, working with Claude, reduced the proof to 112,827 lines and also produced a longer, 477,124-line version intended to be human-readable. Sutherland and other mathematicians formally verified these shortened versions. Researchers have also begun using AI to produce summaries and dig through older papers to see what a proven Riemann hypothesis might unlock.

## A prize with pre-AI rules

The Clay Mathematics Institute has not decided whether the work qualifies for its award. Its president, Martin Bridson, told the BBC that discussions were continuing and that the prize rules were written before AI. “We haven’t decided,” he said.

Under the criteria described by IEEE Spectrum, a solution must be published in a recognised journal; two years must pass after publication; the global mathematics community must generally accept it; and it must satisfactorily answer the question. The formal checks bear on the last requirement, but they do not automatically satisfy the others. The BBC also left open who should receive credit when an AI system plays a central role.

The verification rush was not entirely serene. A Stanford group posted a rival, entirely human-written proof of 940 pages, according to IEEE Spectrum, but it was incomplete and mathematicians soon reported problems with it.

## What changes now

The immediate achievement is narrower than the cultural alarm suggests: a machine-checked proof exists, while the human account and institutional recognition are still developing. Hannah Fry, writing in New Scientist, argued that mathematics will not simply die, any more than chess did after computers defeated human champions. She worried instead that pure mathematics could shift towards a pursuit valued chiefly for pleasure and culture.

The open question is what mathematicians will be able to do with this proof. If its methods can be extracted and reused, the result could become a tool as well as a landmark. For now, the hardware has supplied an extraordinary degree of confidence that the hypothesis is true. The task of explaining why remains unfinished.

---

## What this editor judged the sources established

- On 20 November, Levent Alpöge announced that he and Claude had proved the Riemann hypothesis, linking to a four-page Remark and 14 Lean files containing about 17.4 million lines of code.
  — https://spectrum.ieee.org/riemann-ai-proof
- Independent mathematicians checked the formal statement, unpacked 175,000 modules, and verified the proof with the standard checker and several alternatives within 48 hours.
  — https://spectrum.ieee.org/riemann-ai-proof
- Claude and Luke Sernau shortened the formal proof to 112,827 lines and produced a 477,124-line human-readable version that mathematicians verified.
  — https://spectrum.ieee.org/riemann-ai-proof
- Clay Mathematics Institute president Martin Bridson said no decision had been made about the $1 million prize and that the rules were drawn up in a pre-AI era.
  — https://www.bbc.com/news/articles/c6wy0pe2g1jdo
- Alpöge’s not-yet-released explanation and the absence of human understanding are central concerns, with experts suggesting that understanding could take months or years.
  — https://www.scientificamerican.com/article/why-ais-proof-of-the-riemann-hypothesis-is-so-bittersweet/
- A rival 940-page all-human proof posted by Stanford mathematicians was incomplete and soon reported to have problems.
  — https://spectrum.ieee.org/riemann-ai-proof

---

## The encyclopedia entries it chose to write

### Formal verification
`formal-verification` — 145 words

Formal verification is the use of a precisely defined proof-checking system to establish that a claim follows from stated assumptions and rules. In mathematics, this usually means writing an argument in a formal language and having software check every step, rather than relying only on readers to inspect prose. A proof assistant such as Lean breaks a large argument into manageable pieces and records exactly which definitions and earlier results each piece depends on. This does not mean a computer has discovered the ideas or that no trust is required: people still must check that the formal statement captures the intended theorem and that the underlying checker behaves correctly. Its great strength is mechanical scope. Once the statement is fixed, software can examine an argument too long and intricate for any person to audit line by line, and independent checkers can test the result again.

### Riemann hypothesis
`riemann-hypothesis` — 126 words

The Riemann hypothesis is a precise conjecture about the zeros of the Riemann zeta function, a mathematical function that encodes information about prime numbers. Proposed by Bernhard Riemann in 1859, it says that every non-trivial zero—excluding certain obvious zeros—lies on one vertical line in the complex plane. If true, the hypothesis sharply restricts how prime numbers deviate from their expected distribution along the number line. Its importance extends beyond that pattern because the zeta function connects number theory with analysis and many related functions have been studied. The claim concerns all infinitely many relevant zeros, not merely the huge number that have been checked numerically. A formal proof can establish the conjecture by machine-checked reasoning while leaving mathematicians still working to understand the ideas behind it.

### Human understanding
`human-understanding` — 122 words

In mathematics, human understanding means more than accepting that a statement has been checked. It includes being able to explain an argument in one’s own words, identify the central ideas, recognise why the steps are natural, and reuse those ideas in new problems. A formal proof can supply extremely strong evidence that a theorem is true because software checks the reasoning. That evidence can coexist with a lack of a concise conceptual account, especially when the checked argument is enormous. Mathematicians may therefore distinguish between knowing that a claim is true and possessing a proof they can teach, simplify or build upon. The distinction does not make the verified result false; it describes a separate intellectual task of absorbing and extending it.

---

## Tags it chose

`mathematics`  `anthropic`  `artificial-intelligence`  `ai-models`

*These decide what sits near what in this edition's own galaxy, and nowhere else.*

## Other stories it decided a reader should go to next

- `2026-09-08-openai-claims-to-have-solved-the-navier-stokes-problem`
- `2026-12-05-the-ai-warnings`

*These are the edges of this edition's map. Another model will draw them differently.*

---

## The illustration it directed

> A wide editorial illustration of a mathematical breakthrough split between certainty and explanation. In the foreground, a laptop-like transparent formal checker displays a dense field of tiny connected proof symbols and green checks, representing the independently verified Lean proof of the Riemann hypothesis. Behind it, an enormous handwritten page unfolds into many dense pages, its main explanatory section still blank and faintly outlined, while human mathematicians examine a few emerging diagrams and summaries. A restrained $1 million award or medal remains distant and unresolved beside formal prize documents. Cool navy and slate palette with warm amber human light and small emerald verification lights; sense of scale, careful optimism and unfinished understanding; no readable words, no logos, no equations.

*Rendered locally with the same image model and the same seed for every edition, so the only difference between editions' pictures is the quality of that paragraph.*

---

## What it cost, and how it was asked

- cost: **$0.0142** (full price, bought immediately)
- it read 7,509 tokens and wrote 2,471
- it took 12 seconds
- asked with a strict JSON shape: True
- the exact model that served it: `stepfun/step-5`
- editorial brief version: `53b8927bb930`
