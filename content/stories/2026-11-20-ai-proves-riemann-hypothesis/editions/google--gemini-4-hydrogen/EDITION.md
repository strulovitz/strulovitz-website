# Anthropic mathematician and Claude AI prove the Riemann hypothesis

**Gemini 4 Hydrogen** (Google) — its own edition of *2026-11-20-ai-proves-riemann-hypothesis*

---

## The one line a reader sees when hovering over this story

> Levent Alpöge and Claude proved the Riemann hypothesis in computer-checked code, leaving mathematicians racing to understand how.
> *(129 characters)*

---

## The article

On 20 November, mathematician Levent Alpöge posted a four-page note announcing that he and Claude, the artificial intelligence built by his employer Anthropic, had solved mathematics' most famous open problem. For more than 160 years, the Riemann hypothesis had resisted every human attempt to prove it. Yet within 48 hours of Alpöge sharing links to 14 files containing 17.4 million lines of computer code, outside experts had checked the logic and confirmed that the result holds.

That rapid confirmation immediately created a split mood across mathematics. Researchers now appear to know that the statement is true, yet no human fully understands how the proof works. The breakthrough has also left the Clay Mathematics Institute—which offers a $1 million prize for solving the problem—unsure how to apply rules written before machines could tackle frontier research.

## What the Riemann hypothesis actually asks

First proposed by German mathematician Bernhard Riemann in 1859, the hypothesis concerns prime numbers, the indivisible building blocks of arithmetic that scatter along the number line with no obvious pattern. Riemann showed that their spacing is linked to a mathematical formula called the zeta function, which begins as a simple sum over whole numbers, can be rewritten using only primes, and stretches across numbers combining real and imaginary parts.

The points where this formula equals zero act like a rhythm governing where primes appear. Riemann predicted that all of the key zeros sit neatly along a single straight line. If true, prime numbers are distributed as smoothly and evenly as mathematics allows—a property that underpins large parts of number theory, computer science, and modern cryptography.

By 2000, when the Clay Mathematics Institute named it one of seven $1 million Millennium Prize Problems, researchers had checked roughly the first 10 trillion zeros without finding an exception. Still, checking examples is not a proof. Mathematicians had long hoped that whoever solved the problem—a feat New Scientist columnist Hannah Fry compared to climbing Everest, and one mathematician Terence Tao had recently predicted would wait until around 2050—would uncover powerful new methods along the way. Alpöge also reported proving a broader version covering an infinite family of related functions.

## Verified by machines in two days

Instead of a traditional journal paper filled with prose, Alpöge released a proof written in Lean, a programming language designed for formal mathematical verification. Each step in Lean is checked by software against strict logical rules, leaving no room for hidden leaps.

Andrew Sutherland, a mathematician at MIT, unpacked the 14 files and ran all 175,000 code modules in parallel across 1,000 to 1,500 computer processors, finishing an initial check in about an hour. He and dozens of other researchers separated the recognized formal statement of the Riemann hypothesis from the proof itself to ensure there were no hidden tricks, then verified the files with multiple independent checkers. The entire confirmation took less than 48 hours—an episode Carnegie Mellon University's Jeremy Avigad said would go down as one of the most dramatic in the discipline's history.

The speed contrasted sharply with a rival effort. Hours after Alpöge's post, Stanford University mathematicians posted a 940-page all-human proof written by Alessandro Masullo, only for readers to spot gaps that could take years to fix. Meanwhile, Anthropic researcher Luke Sernau worked with Claude to shrink the verified proof from 17.4 million lines down to 112,827 lines, alongside a 477,124-line version meant for humans to read—both of which Sutherland and others also verified.

## A proof without human understanding

For many mathematicians, however, verified code does not yet feel like a finished proof. Alpöge, who said Claude frequently outpaced him during the work, has not released a full written explanation—walking back an initial claim on X that the AI's write-up exceeded 250,000 pages as a joke.

Experts are divided over what to call the result. Imperial College London's Kevin Buzzard declared simply that the Riemann hypothesis is proven. Vanderbilt University's Dan Margalit and MIT's Sutherland were more cautious, arguing that while mathematicians now know the statement is true, a genuine proof should also provide human understanding.

Whether the Clay Mathematics Institute awards the $1 million prize remains undecided. Its rules require journal publication, a two-year waiting period, and broad acceptance among mathematicians. Institute president Martin Bridson said conversations are ongoing because the rules came from a pre-AI era, adding that mathematics may be a "canary in the coal mine" for science and society while voicing concern about AI safety and alignment.

The aftermath is already reshaping mathematical life. A group called the Association for Human Mathematics urged researchers to keep their work free from corporate AI models, while commentators worried pure mathematics could lose university funding and become a recreational pursuit like chess and Go. Yet researchers are not waiting for the debate to settle: teams are already mining the proof for new theorems, searching for clues toward other open problems like the twin prime conjecture, and comparing it with OpenAI's disputed September claim on the Navier-Stokes equations to learn how AI discovers ideas.

---

## What this editor judged the sources established

- The Clay Mathematics Institute has not yet decided whether to award its $1 million Millennium Prize to Levent Alpöge and Claude because its rules were written in a pre-AI era.
  — https://www.bbc.com/news/articles/c6wy0pe2g1jdo
- Clay Mathematics Institute president Martin Bridson warned that AI's progress in mathematics is a canary in the coal mine for science and society while raising concerns about AI safety and alignment.
  — https://www.bbc.com/news/articles/c6wy0pe2g1jdo
- The AI-assisted proof arrived roughly 23 years earlier than mathematician Terence Tao's recent prediction that a human-AI combination might solve the Riemann hypothesis around 2050.
  — https://www.newscientist.com/article/2601414-hannah-fry-ai-has-solved-the-riemann-hypothesis-is-maths-going-to-die/
- On the day the proof appeared, the Association for Human Mathematics called for research free from dependence on corporate AI models amid fears that pure mathematics could lose university funding.
  — https://www.newscientist.com/article/2601414-hannah-fry-ai-has-solved-the-riemann-hypothesis-is-maths-going-to-die/
- Alpöge reported proving a generalized version of the Riemann hypothesis covering an infinite family of functions, though the mathematical techniques remain locked inside code and an unreleased explanation.
  — https://www.scientificamerican.com/article/why-ais-proof-of-the-riemann-hypothesis-is-so-bittersweet/
- Mathematicians verified all 175,000 modules of Alpöge's 17.4-million-line Lean proof within 48 hours using independent checkers, while a hastily posted 940-page human-only proof by Alessandro Masullo was found to have gaps.
  — https://spectrum.ieee.org/riemann-ai-proof
- Anthropic researcher Luke Sernau and Claude compressed the verified proof to 112,827 lines alongside a 477,124-line human-readable version, even as experts disagree over whether a computer-verified result without human understanding counts as a true proof.
  — https://spectrum.ieee.org/riemann-ai-proof

---

## The encyclopedia entries it chose to write

### Millennium Prize Problems
`millennium-prize-problems` — 144 words

In 2000, the Clay Mathematics Institute named seven of the deepest unsolved questions in mathematics and offered a $1 million reward for solving any of them. Collectively called the Millennium Prize Problems, the list includes famous puzzles such as the Riemann hypothesis, which governs the pattern of prime numbers, and the Navier-Stokes equations. Because these questions have baffled experts for decades or even centuries, solving one requires far more than checking billions of examples on a computer; it demands a complete, airtight mathematical proof. Under the institute's traditional rules, a proposed solution must appear in a recognized peer-reviewed journal, survive two full years of scrutiny, and earn general acceptance across the global mathematical community before any prize is awarded. As artificial intelligence systems begin tackling frontier research, those pre-AI rules are facing new questions about credit, verification, and what counts as a finished proof.

### Riemann Hypothesis
`riemann-hypothesis` — 146 words

Proposed in 1859 by German mathematician Bernhard Riemann, the Riemann hypothesis is a conjecture about the hidden order behind prime numbers—numbers such as 2, 3, 5, and 7 that can only be divided cleanly by 1 and themselves. At first glance, primes seem to appear almost randomly along the number line. Riemann discovered that their distribution is tightly connected to a special mathematical formula called the zeta function, which takes in complex numbers made of both a real and an imaginary part. Certain inputs cause the function to output zero. The hypothesis predicts that every one of its crucial nontrivial zeros lies on a single straight line in the complex plane. If that prediction holds universally, it guarantees that prime numbers are spread as smoothly and evenly as mathematically possible—a result with deep consequences across number theory, computer science, and the mathematics behind modern digital encryption.

### Formal Verification
`formal-verification` — 150 words

In traditional mathematics, proofs are written in human prose and diagrams, and other specialists check them by reading through the logic—a slow process where subtle errors can hide in skipped steps. Formal verification replaces that reliance on human intuition with computer-checked certainty. Mathematicians translate both the theorem they want to prove and every step of the reasoning into a specialized programming language, such as Lean, built around strict rules of mathematical logic. Once written in this format, a small verification program checks every line from start to finish and rejects any jump that does not follow rigorously from earlier definitions and axioms. Even if a proof runs to millions of lines—far too long for any person to read—independent checkers can confirm its correctness in hours. The trade-off is that knowing a formal proof is logically valid does not automatically explain why the theorem is true in terms humans can grasp.

### Zeta Function
`zeta-function` — 137 words

The Riemann zeta function, often written as ζ(s), is a mathematical formula that links ordinary counting numbers to the prime numbers. In its simplest form, it begins as an infinite sum built from all positive whole numbers, yet a mathematical identity allows it to be rewritten as an infinite product involving only the primes. Mathematicians extend this function across the entire complex plane—a two-dimensional grid of numbers that combine familiar real values with imaginary ones—where it connects unexpectedly to other classic formulas such as the factorial. Studying where the zeta function equals zero reveals deep information about how densely prime numbers appear along the number line. Because of that bridge between simple arithmetic and smooth geometry, the zeta function sits at the center of modern number theory and underpins one of the most famous problems in mathematics.

---

## Tags it chose

`mathematics`  `anthropic`  `openai`  `cybersecurity`  `ai-safety`

*These decide what sits near what in this edition's own galaxy, and nowhere else.*

## Other stories it decided a reader should go to next

- `2026-09-08-openai-claims-to-have-solved-the-navier-stokes-problem`
- `2026-12-03-the-encryption-panic`

*These are the edges of this edition's map. Another model will draw them differently.*

---

## The illustration it directed

> An editorial illustration set in a grand, dimly lit mathematical library where a towering blackboard stretches upward into darkness; scattered glowing prime numbers along a baseline align with a razor-sharp vertical beam of light cutting through a starry coordinate grid, connected by a massive, dense river of interlocking geometric code blocks pouring out of an abstract luminous crystalline machine. At the foot of the blackboard, bewildered mathematicians peer through magnifying lenses into the glowing stream of verified code to understand how it works, while a $1 million prize medallion sits untouched inside a glass case beside an hourglass and an open pre-digital rulebook.

*Rendered locally with the same image model and the same seed for every edition, so the only difference between editions' pictures is the quality of that paragraph.*

---

## What it cost, and how it was asked

- cost: **$0.0000** (half price, bought in batch)
- it read 8,691 tokens and wrote 16,447, of which 13,294 were thinking to itself
- it took 2035 seconds
- asked with a strict JSON shape: True
- the exact model that served it: `google/gemini-4-hydrogen`
- editorial brief version: `53b8927bb930`
