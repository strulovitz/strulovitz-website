# AI-assisted Riemann hypothesis proof passes computer checks, awaits human understanding

**MiniMax M4** (MiniMax) — its own edition of *2026-11-20-ai-proves-riemann-hypothesis*

---

## The one line a reader sees when hovering over this story

> Levent Alpöge and Claude announced a computer-checked Riemann hypothesis proof; it is not yet understood, and the $1m prize is undecided.
> *(137 characters)*

---

## The article

On 20 November 2026, Levent Alpöge, a mathematician at Anthropic, announced that he and Claude had proved the Riemann hypothesis. His four-page “Remark” linked to 14 files containing 17.4 million lines of Lean, a programming language used to check mathematical arguments. Within 48 hours, outside mathematicians had subjected the code to repeated checks. The checkers accepted it. No person yet fully understood why the argument worked.

## What the hypothesis says

Prime numbers are the building blocks of the whole numbers, yet their positions on the number line look erratic. The zeta function links that apparent disorder to a deeper pattern. It can begin as a sum over whole numbers and be rewritten as a product over primes. In 1859, Bernhard Riemann proposed that every nontrivial zero of the function lies on one straight line in the plane of complex numbers, which include real and imaginary parts. These zeros are the points where the function equals zero that matter most for prime distribution. If the claim is true, primes are distributed as smoothly and evenly as possible.

The problem resisted proof for more than 160 years. In 2000, the Clay Mathematics Institute made it one of its seven Millennium Prize Problems. Its consequences reach beyond pure mathematics into cryptography and computer science.

## A check is not yet an explanation

A formal proof translates an argument into exact machine-readable steps. A checker confirms that each step follows from the previous ones. Andrew Sutherland unpacked all 175,000 modules and checked them in parallel. He says that took about an hour on roughly 1,000 to 1,500 processor cores. He and other mathematicians also confirmed that the proof used a recognised formal statement of the hypothesis, formulated independently about three years earlier, rather than a simplified substitute. They separated the statement from the proof and used both the standard checker and several alternatives, with dozens of mathematicians repeating the work.

That is strong evidence that the code proves the stated theorem. It does not show that a person can follow the strategy. A rival, 940-page, all-human proof by Alessandro Masullo, posted by a group of Stanford mathematicians, was incomplete and soon drew reports of problems; IEEE Spectrum said completing and verifying it could take years.

Peter Hall reported that outside experts had validated the AI-assisted proof by the Saturday after the announcement, while its techniques remained buried in millions of lines and Alpöge had not released an AI-written explanation. By 2 December 2026, IEEE Spectrum reported that Luke Sernau and Claude had compressed the proof to 112,827 lines and produced a longer, 477,124-line human-readable version. Sutherland and others had formally checked both. A group had also begun trying to understand the mathematics inside them.

## What counts as a proof

The sources preserve a real disagreement. Kevin Buzzard says the hypothesis is proven. Andrew Sutherland says mathematicians now know it is true, but that a proof should also be an argument other mathematicians can understand; by that standard, he says, there is no proof yet. Dan Margalit likewise regards human understanding as the point of mathematics.

This is not a dispute about what the checkers returned. It is a dispute about whether a checked argument is enough, or whether an explanation is part of the result. Hall’s worry is that the long-awaited techniques have not yet surfaced. Researchers are now using AI to extract ordinary-language summaries and translations, and a group has started a project to interpret the proof and identify its mathematical advances.

## The prize and the future

The Clay Institute has not renamed the hypothesis a theorem or awarded the $1m. Its rules require publication in a recognised journal, two years after publication, general acceptance among mathematicians worldwide, and a satisfactory answer to the problem. IEEE Spectrum says only the last criterion could plausibly be met so far. That is separate from the outside checks: the BBC reported that the institute still described its formal verification process as incomplete.

Martin Bridson, the institute’s president, told the BBC that conversations were ongoing and no decision had been made. The rules, he said, were written before AI played this role.

Credit is unresolved too. Alpöge has been open about Claude’s contribution, saying it often outpaced him and left him in awe. That candour makes the unresolved issue of shared credit concrete.

The wider consequences are contested. Hannah Fry argues that if machines can provide useful mathematics faster and more cheaply, pure mathematics may be defended as culture, like orchestras or Latin, rather than as an engine of economic value. She does not think mathematics will die, comparing its prospects with chess and Go after computers beat leading players. Bridson calls mathematics a canary in the coal mine for AI’s effects on science and society.

For now, the checkers can establish whether the encoded argument proves the encoded statement. People must still determine what the argument means, what it teaches, and who deserves the credit.

---

## What this editor judged the sources established

- On 20 November, Levent Alpöge announced that he and Claude had proved the Riemann hypothesis, linking a four-page remark to 14 files containing 17.4 million lines of Lean.
  — https://spectrum.ieee.org/riemann-ai-proof
- Andrew Sutherland and other mathematicians checked 175,000 modules with standard and alternative checkers in less than 48 hours, after confirming the proof used a recognised formal statement.
  — https://spectrum.ieee.org/riemann-ai-proof
- Scientific American reported that outside experts had validated the proof by the Saturday after its announcement, but that its techniques remained buried in millions of lines and Alpöge had not released an AI-written explanation.
  — https://www.scientificamerican.com/article/why-ais-proof-of-the-riemann-hypothesis-is-so-bittersweet/
- Kevin Buzzard says the hypothesis is proven, while Andrew Sutherland says it is known to be true but does not yet have a proof by his standard of human understanding.
  — https://spectrum.ieee.org/riemann-ai-proof
- Clay’s rules require journal publication, a two-year wait, general acceptance and a satisfactory answer, so a computer check alone does not make a Millennium solution official.
  — https://spectrum.ieee.org/riemann-ai-proof
- The BBC reported that Clay still had a formal verification process to complete and that its president, Martin Bridson, had not decided whether an AI-assisted mathematician could claim the $1m prize.
  — https://www.bbc.com/news/articles/c6wy0pe2g1jdo
- Hannah Fry argues that machine-generated useful mathematics could leave pure mathematics funded as a cultural pursuit rather than for economic value, though she does not think mathematics will die.
  — https://www.newscientist.com/article/2601414-hannah-fry-ai-has-solved-the-riemann-hypothesis-is-maths-going-to-die/

---

## The encyclopedia entries it chose to write

### Riemann hypothesis
`riemann-hypothesis` — 149 words

The Riemann hypothesis is a mathematical claim about prime numbers, the basic multiplicative building blocks of the whole numbers. Primes appear irregularly, but their overall distribution is closely connected to a function called the zeta function. The hypothesis says every nontrivial zero of that function lies on one straight line in the complex plane, the plane of numbers that can have real and imaginary parts. “Nontrivial” distinguishes the zeros most relevant to prime distribution from simpler, already understood zeros. If the claim is true, primes are distributed as smoothly and evenly as possible despite their uneven local spacing. Bernhard Riemann proposed it in 1859, and it became one of the Millennium Prize Problems in 2000. A valid proof would be more than an isolated result: it could reveal new methods for studying numbers and would have consequences for fields that depend on prime-number structure, including cryptography and computer science.

### Zeta function
`zeta-function` — 165 words

The zeta function is a mathematical function that begins as an infinite sum over the positive whole numbers. It adds one divided by each whole number raised to a power, with the exponent usually written as s. That exponent can be a complex number, meaning it may have both a real and an imaginary part. For some values of s, the original sum does not settle to a finite value, so mathematicians extend the function while preserving its behaviour where the sum does work. In the region where both forms are valid, a crucial identity rewrites the function as an infinite product involving only prime numbers. That identity is why the zeta function sits at the centre of questions about how primes are distributed. Its zeros are inputs for which the function outputs zero. Some are called trivial zeros; the others are the nontrivial zeros studied by the Riemann hypothesis. The function also connects to other areas of mathematics, including formulas related to the factorial.

### Formal verification
`formal-verification` — 173 words

Formal verification turns a mathematical claim into precise statements that a computer can check step by step. Instead of relying on a reader to judge whether a logical leap is justified, the proof supplies every step in a formal language. A relatively small, carefully audited program called a proof checker then confirms that each step follows from earlier steps, definitions and accepted assumptions. Lean is one programming language and system used for this purpose. A successful check establishes that the encoded argument proves the encoded theorem; it does not automatically establish that the theorem was encoded correctly. That is why reviewers separately compare the formal statement with the intended mathematical problem and may use independent checkers. Formal verification is especially useful for arguments too large or intricate for a person to inspect reliably. It can provide strong assurance of correctness, but it does not by itself explain why the argument works, reveal a simple intuition, or show which ideas are new. Those tasks still require people to read, translate and interpret the proof.

### Millennium Prize Problems
`millennium-prize-problems` — 157 words

The Millennium Prize Problems are seven major mathematical questions selected by the Clay Mathematics Institute in 2000. Each carries a $1 million prize under the institute’s rules. They were chosen because they had resisted solution for decades or centuries and were regarded as central challenges in mathematics. The list includes the Riemann hypothesis and the Navier-Stokes existence and smoothness problem. The award process is deliberately slow: a proposed solution must be published in a recognised journal, remain published for two years, achieve general acceptance in the worldwide mathematics community, and satisfactorily answer the original question. These conditions distinguish an announced result from an officially accepted one. The rules were written before AI systems could play a large role in research, so they do not neatly settle how credit should be divided between a person and a model. The prize therefore tests both mathematical correctness and an institution’s ability to apply older rules to new forms of collaboration.

---

## Tags it chose

`ai`  `mathematics`  `formal-verification`  `anthropic`  `cryptography`

*These decide what sits near what in this edition's own galaxy, and nowhere else.*

## Other stories it decided a reader should go to next

- `2026-09-08-openai-claims-to-have-solved-the-navier-stokes-problem`
- `2026-12-03-the-encryption-panic`

*These are the edges of this edition's map. Another model will draw them differently.*

---

## The illustration it directed

> An editorial cutaway illustration arranged from left to right. At left, a horizontal number line has irregular glowing dots labelled “prime numbers”; above it, a complex-plane grid shows zero points aligned on one bright straight line, with thin threads linking the line to the primes. In the centre, a small four-page “Remark” unfolds into a vast ribbon of code labelled “17.4 million lines of Lean” and passes through a transparent checker that emits green check marks. Beside the ribbon, a mathematician labelled “Levent Alpöge” and a luminous AI form labelled “Claude” stand on opposite sides of a balance, indicating shared credit. A second human with a magnifying glass faces a foggy, knotted core inside the code marked “not yet understood.” At right, a $1m cheque sits behind a gate with four locks labelled “journal,” “two years,” “general acceptance,” and “satisfactory answer.” Use a clear visual hierarchy, warm human figures against cool machine elements, and no decorative clutter.

*Rendered locally with the same image model and the same seed for every edition, so the only difference between editions' pictures is the quality of that paragraph.*

---

## What it cost, and how it was asked

- cost: **$0.0879** (full price, bought immediately)
- it read 7,510 tokens and wrote 26,860, of which 23,567 were thinking to itself
- it took 331 seconds
- asked with a strict JSON shape: True
- the exact model that served it: `minimax/minimax-m4`
- editorial brief version: `53b8927bb930`
