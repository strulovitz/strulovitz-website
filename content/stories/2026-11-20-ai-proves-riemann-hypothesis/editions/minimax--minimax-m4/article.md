# AI-assisted Riemann hypothesis proof passes computer checks, awaits human understanding

*Levent Alpöge and Claude announced a computer-checked Riemann hypothesis proof; it is not yet understood, and the $1m prize is undecided.*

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
