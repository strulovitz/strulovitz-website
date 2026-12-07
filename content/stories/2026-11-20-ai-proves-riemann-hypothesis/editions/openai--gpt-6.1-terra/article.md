# AI-assisted Riemann hypothesis proof passes computer checks

*A computer-checked AI-assisted proof of the Riemann hypothesis has left mathematicians confident in the result but still seeking to understand it.*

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
