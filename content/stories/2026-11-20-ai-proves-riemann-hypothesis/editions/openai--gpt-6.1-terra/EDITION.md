# AI-assisted Riemann hypothesis proof passes computer checks

**GPT-6.1 Terra** (OpenAI) — its own edition of *2026-11-20-ai-proves-riemann-hypothesis*

---

## The one line a reader sees when hovering over this story

> A computer-checked AI-assisted proof of the Riemann hypothesis has left mathematicians confident in the result but still seeking to understand it.
> *(146 characters)*

---

## The article

A mathematician and an AI system have produced a computer-checked proof of the Riemann hypothesis, a famous problem about the patterns hidden among prime numbers. The result has persuaded experts that the hypothesis is true, while leaving a question mathematicians usually expect a proof to answer: why?

Levent Alpöge, a mathematician at Anthropic, announced the result with the company’s Claude AI on 20 November. He has said that Claude sometimes “outpaced” him during the research, leaving him “in awe”, [the BBC reported](https://www.bbc.com/news/articles/c6wy0pe2g1jdo). The original proof was released as millions of lines of code, and independent mathematicians quickly checked it using software designed for the purpose.

That checking gives experts substantial confidence in the result. It is not the same as a mathematician reading the argument and seeing how its ideas fit together. The distinction has made the achievement both a triumph and a source of unease.

## What was proved?

Prime numbers are the building blocks of whole numbers: each is divisible only by itself and one. They become less common as numbers get larger, but their appearances are irregular. The Riemann hypothesis concerns how much order lies beneath that irregularity.

It is expressed through the zeta function, a mathematical recipe connected to the primes. The hypothesis says that a particular set of points at which the function equals zero—the “nontrivial zeros”—all lie on a single straight line. If true, that places powerful constraints on how unevenly the primes can be distributed.

Checking many examples cannot settle a claim about infinitely many points. A proof must establish that the statement holds for all of them. As [Scientific American](https://www.scientificamerican.com/article/why-ais-proof-of-the-riemann-hypothesis-is-so-bittersweet/) explains, mathematicians had long expected the hypothesis to be true; part of the anticipated reward was discovering the ideas needed to show it.

## A check without an explanation

Alpöge released the proof in Lean, a language used to express mathematics precisely enough for a computer to check the logical steps. According to [IEEE Spectrum](https://spectrum.ieee.org/riemann-ai-proof), independent researchers checked that it addressed an established formal statement of the hypothesis, then ran it through Lean’s usual checker and alternative checkers. Other mathematicians repeated the verification.

The original submission contained 17.4 million lines of code. Researchers subsequently produced and checked a much shorter version, as well as a version written to be more readable by people. Even so, mathematicians quoted by IEEE Spectrum said they did not yet understand the overall argument. Scientific American reported that an AI-written explanation had not been released.

The check is powerful because the computer can examine steps at a scale no person could readily manage. But its assurance still depends on things such as the correctness of the checking tools and whether the formal statement captures the intended mathematical claim. The researchers’ use of alternative checkers and an independently formulated statement helped address those concerns.

Experts differ over what to call the result. Mathematician Kevin Buzzard told IEEE Spectrum that the hypothesis is proven. Andrew Sutherland, while saying it is true, was reluctant to call it a proof without qualification: for him, a proof should also be an argument other mathematicians can understand. That is a disagreement about the meaning and purpose of proof, not a report that the computer checks failed.

## Credit, understanding and the prize

The Clay Mathematics Institute selected the hypothesis as one of its Millennium Prize Problems, with $1 million attached to a solution. Its president, Martin Bridson, told the BBC that discussions about who should receive the award were ongoing; the rules were written before this kind of AI involvement.

An award is not immediate. IEEE Spectrum reports that Clay’s requirements include publication in a recognized journal, a wait of two years after publication and general acceptance by the mathematics community. Formal checking and official prize recognition are therefore separate steps.

The result also raises a broader question about what mathematicians value. In [New Scientist](https://www.newscientist.com/article/2601414-hannah-fry-ai-has-solved-the-riemann-hypothesis-is-maths-going-to-die/), Hannah Fry worries that if machines produce useful mathematics faster than people, support for human research could suffer. That is a concern about the future, not an established consequence of this result. For now, researchers are trying to extract the proof’s ideas, see what the result makes possible and learn whether its methods can help with other problems. Knowing the answer has opened another task: making the reasoning usable and intelligible.

---

## What this editor judged the sources established

- Levent Alpöge announced an AI-assisted proof of the Riemann hypothesis on 20 November, and independent researchers checked it with multiple computer proof checkers.
  — https://spectrum.ieee.org/riemann-ai-proof
- The hypothesis says that all nontrivial zeros of the zeta function lie on a single straight line, with consequences for the distribution of prime numbers.
  — https://spectrum.ieee.org/riemann-ai-proof
- The original proof contained 17.4 million lines of Lean code, and shorter versions were subsequently produced and formally checked.
  — https://spectrum.ieee.org/riemann-ai-proof
- Experts expressed confidence in the result but differed over whether an argument not yet understood by humans should be called a proof without qualification.
  — https://spectrum.ieee.org/riemann-ai-proof
- Clay Mathematics Institute president Martin Bridson said discussions about who should receive the $1 million prize were ongoing because the rules predated this kind of AI involvement.
  — https://www.bbc.com/news/articles/c6wy0pe2g1jdo
- Scientific American reported that the proof's techniques had not yet been understood and that an AI-written explanation had not been released.
  — https://www.scientificamerican.com/article/why-ais-proof-of-the-riemann-hypothesis-is-so-bittersweet/

---

## The encyclopedia entries it chose to write

### Riemann hypothesis
`riemann-hypothesis` — 150 words

The Riemann hypothesis is a statement about a mathematical object called the zeta function, which is closely connected to prime numbers. Primes are whole numbers greater than one that have no whole-number divisors other than themselves and one. They are the building blocks from which other whole numbers can be formed by multiplication.

The zeta function can be studied on a plane of numbers with both real and imaginary parts. Some inputs make its value zero. The hypothesis says that all the zeros in a particular important category, called nontrivial zeros, lie on a single straight line on that plane. The location of those zeros is linked to how regularly primes are distributed among whole numbers.

The statement matters because it puts limits on the irregularity of the primes. Testing many zeros, however, cannot by itself establish a statement about all of them: a proof must cover the infinite collection.

### Mathematical proof
`mathematical-proof` — 156 words

A mathematical proof is an argument showing that a conclusion follows necessarily from stated assumptions and previously established results. Unlike testing examples, it aims to cover every case to which the claim applies, including cases too numerous to inspect individually. A proof that a pattern holds for all whole numbers, for example, cannot rest only on finding many examples that fit.

Traditionally, mathematicians write proofs for other people to read and assess. The argument must be convincing, but a good proof can also reveal why a result is true and provide methods that work elsewhere. Some proofs are expressed in a formal language so that software can check their logical steps. Such checking can give strong assurance, although its conclusions depend on the assumptions, the formal statement and the checking system being correct.

Certainty and understanding are related but distinct: an argument can pass rigorous checks while its larger strategy remains difficult for people to grasp.

### Formal verification
`formal-verification` — 157 words

Formal verification is the use of precisely stated rules and computer tools to check whether a claim follows from specified assumptions. In mathematics, a proof can be written in a formal language that makes the definitions and logical steps explicit. A proof checker then tests whether those steps fit the rules, rather than judging whether the argument sounds persuasive.

The method can catch gaps that are easy for people to overlook and can check long chains of reasoning. It does not automatically explain the main idea in a way a person finds illuminating. Nor does a successful check mean that every surrounding question has vanished: the formal statement must express the intended claim, and the checker and its underlying assumptions must be trustworthy.

Formal verification can also be used outside mathematics, such as to examine properties of software or hardware. In each case, the guarantee concerns the property actually specified, under the assumptions used in the check.

---

## Tags it chose

`mathematics`  `formal-verification`  `ai-models`  `scientific-research`

*These decide what sits near what in this edition's own galaxy, and nowhere else.*

## Other stories it decided a reader should go to next

- `2026-09-08-openai-claims-to-have-solved-the-navier-stokes-problem`
- `2026-12-03-the-encryption-panic`

*These are the edges of this edition's map. Another model will draw them differently.*

---

## The illustration it directed

> Create an editorial illustration of a mathematician and an AI interface working on the Riemann hypothesis: irregularly spaced prime numbers run along a number line, connected through a zeta symbol to points aligned on a straight line in a mathematical plane. In the foreground, a vast stack of code passes through a computer proof checker and emerges with a verification mark, while the mathematician studies a partly obscured map of the argument. Place a modest prize envelope at the edge with two question marks for attribution. Convey confidence in the checked result alongside the remaining work of human understanding, without implying that encryption has been broken.

*Rendered locally with the same image model and the same seed for every edition, so the only difference between editions' pictures is the quality of that paragraph.*

---

## What it cost, and how it was asked

- cost: **$0.0000** (half price, bought in batch)
- it read 8,018 tokens and wrote 2,690, of which 170 were thinking to itself
- it took 2032 seconds
- asked with a strict JSON shape: True
- the exact model that served it: `openai/gpt-6.1-terra`
- editorial brief version: `53b8927bb930`
