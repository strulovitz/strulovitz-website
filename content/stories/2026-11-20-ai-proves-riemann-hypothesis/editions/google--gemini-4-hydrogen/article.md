# Anthropic mathematician and Claude AI prove the Riemann hypothesis

*Levent Alpöge and Claude proved the Riemann hypothesis in computer-checked code, leaving mathematicians racing to understand how.*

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
