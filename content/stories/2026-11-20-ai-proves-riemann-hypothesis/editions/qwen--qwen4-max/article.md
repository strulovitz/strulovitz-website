# Riemann proof verified in 48 hours, but no human understands it yet

*An Anthropic mathematician and Claude proved the Riemann hypothesis; computers checked it in 48 hours, but no human understands it yet.*

On 20 November, Levent Alpöge, a mathematician at the AI company Anthropic, posted a four-page note claiming that he and Anthropic’s model Claude had proved the Riemann hypothesis, the most famous open problem in mathematics, uncracked since Bernhard Riemann posed it in 1859. The note linked to 14 files containing 17.4 million lines of Lean, a language in which proofs are written so a computer can check them. Alpöge has been open about the machine’s part, saying it often “outpaced” him and left him “in awe”.

Within 48 hours, dozens of mathematicians had run those checks and pulled the argument apart. It held. What nobody has yet is an explanation a human can follow, and that gap has turned a triumph into an argument about what mathematics is for.

## What the hypothesis says

Prime numbers — 2, 3, 5, 7, 11 — are divisible only by themselves and one. They thin out as you count upwards, but untidily. Riemann studied a function, the zeta function, that can be written as a product built only from the primes; the inputs where it equals zero encode the rhythm of how primes are scattered. His guess was that all the interesting zeros sit on one straight line, which would mean the primes are spread as evenly as they possibly can be.

Almost everyone assumed it was true. Peter Hall notes in Scientific American that the first 10 trillion or so zeros had already been checked and all behaved. But the answer was never really the prize. The prize was the machinery a solver would have to invent, expected to reshape how mathematicians think about numbers. Primes also underpin the encryption that guards online payments, so this was never only a puzzle. Alpöge says his proof covers an infinite family of related functions, not just the original.

## Two days of checking

The checking was quick because the proof was built to be checked by machine. MIT’s Andrew Sutherland told IEEE Spectrum he unpacked the files and verified all 175,000 modules in parallel — about an hour on 1,000–1,500 processor cores. Others confirmed he had proved the recognised statement of the hypothesis, formalised independently some three years earlier, rather than an easier cousin, and separated statement from proof into two files to be sure, as Sutherland put it, “that there’s no funny business going on”. Alternative checking programs agreed.

A Stanford group hurried out a rival “all human, with no AI” proof, 940 pages by Alessandro Masullo. It was incomplete, problems surfaced fast, and finishing it could take years. Anthropic’s Luke Sernau meanwhile used Claude to compress the proof to 112,827 lines and produce a 477,124-line human-readable version; those were verified too.

“The fact that we’re not in that nightmare scenario is not because of AI,” Sutherland said. “It’s because of formalized mathematics.”

## Proved, or merely known to be true

Here the mathematicians disagree openly. Kevin Buzzard of Imperial College London: “Yes, the Riemann Hypothesis is proven.” Sutherland won’t say it flatly — we know it is true, but a proof is also an argument others can understand, “and by that standard we do not yet have one”. Vanderbilt’s Dan Margalit is as sure as he can be that it is correct, and says human understanding “is the whole point”.

The Clay Mathematics Institute offers $1m for each of seven Millennium Prize Problems, and requires publication in a recognised journal, two years to pass, general acceptance, and a satisfactory answer. Only the last is arguably met. Its president, Martin Bridson, told the BBC that talks about the money are ongoing: the rules “were drawn up in a pre-AI era”. The BBC frames the prize as awaiting formal verification; Spectrum reports the machine checks were done in two days and the remaining wait is procedural.

The other AI maths claim is murkier. The BBC dates OpenAI’s Navier–Stokes result to September and reports accusations that it leaned on others’ work without acknowledgement; Spectrum calls it “this summer” and still hotly debated. The BBC also reports estimates that the labs are spending tens of millions of dollars on computing time to chase these prizes.

## What stings

Hannah Fry, in New Scientist, points out that Terence Tao expected this around 2050 — out by about 23 years and six weeks. The Association for Human Mathematics published a statement the same day urging a future free of dependence on AI models “and their corporate owners”.

Hall’s complaint is quieter: the techniques are buried in code and in an AI-written explanation Alpöge hasn’t released. He said it ran past 250,000 pages, then called the number a joke. Understanding may be months or years away. One mathematician told the BBC it was “slightly unsatisfying” to have a proof no human fully understands.

Fry’s worry is funding. Pure maths was paid for because occasional useless beauty turned out to run the economy; if machines deliver the useful parts faster, maths becomes an orchestra, kept because it is civilised. Chess and Go, she notes, survived their machines. Bridson’s warning is broader: mathematics is “the canary in the coal mine”.

The proof is already being mined — for old results it unlocks, for parts reusable against the twin prime conjecture, and for clues about how ideas emerge at all.
