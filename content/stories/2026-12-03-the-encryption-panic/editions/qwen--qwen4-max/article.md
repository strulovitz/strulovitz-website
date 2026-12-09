# NSA and eight tech firms urge urgent encryption upgrades, details withheld

*The NSA and eight tech firms urged encryption upgrades over undisclosed AI findings, while insisting there is no immediate threat.*

Eight of the world's largest technology companies — Amazon, Anthropic, Apple, Cloudflare, Google, Microsoft, OpenAI and Oracle — have signed a joint statement urging governments and organisations to update their encryption "as soon as possible". Shortly before, the US National Security Agency, which almost never speaks in public, issued warnings of its own.

Neither said what had been found.

That gap is where the rest of the story happened: a slide in Bitcoin, a public quarrel between security experts, and a great deal of guessing.

## What the warnings actually say

The NSA and two other federal bodies said recent advances in AI models' mathematical problem-solving had "real implications" for encryption, and that AI companies had made discoveries affecting "some cryptographic systems currently in use". They also said those advances were not an "immediate and widespread threat". A separate NSA advisory told national defence systems, including classified and military networks, to accelerate their move to post-quantum cryptography immediately.

Nobody would name the affected system, describe the weakness or say who found it. Ollie Whitehouse, chief technology officer of Britain's National Cyber Security Centre, would not even say whether the problem was a theoretical quantum attack or something an ordinary computer could do today. "I appreciate that there is rampant speculation," he said, "but I think we have given a very clear path forward."

## Why the maths is the soft part

Encryption is not a metal lock. It is a maths problem believed to be too hard to solve, wrapped around your data. RSA, an older method still common in legacy hardware, rests on the difficulty of splitting enormous numbers into their prime factors. Elliptic-curve cryptography, used by Signal, WhatsApp and the blockchains behind crypto assets, rests on a different hard problem. Neither has ever been proved hard. They are believed hard because decades of clever people have tried and failed.

That is why AI matters here: these systems are getting good at mathematics, and mathematics is what encryption is made of. Mathematicians working with advanced AI models announced a proof of the Riemann hypothesis in late November; this week Anthropic published papers on lattice cryptography, one of the families of methods meant to replace today's encryption. Anthropic called its finding — a weakness in a specialised quantum-resistant scheme — theoretical. Whitehouse said the current alarm was not about that published research but "related to other algorithms currently in use".

Asked on X what was vulnerable, Cloudflare's chief executive Matthew Prince told a user to assume "anything that uses RSA or elliptic-curve cryptography".

## The row about tone

Prince's first post read: "Yes, we were briefed on something. Yes, it's a big deal. No, we can't give you all the details yet." He suggesting the new standards might be better called "post-AI". Hours later he added that "we're not doomed", but that "this is no longer a drill". Elon Musk posted that "older protocols are no longer secure".

Ciaran Martin, a former head of the NCSC, called Prince's original post "grotesquely irresponsible", noting that Britain's official guidance has not changed. Rob Joyce, who once ran the NSA's cybersecurity directorate, was blunter about the mood: "This is a strategic call to arms. It is not a tactical emergency."

Markets took the other view. Bitcoin fell more than 10 per cent on Thursday to its lowest in more than two years, after Bernstein analysts wrote that crucial parts of its cryptography "could be broken by a future quantum computer".

## What anyone should actually do

For most people, nothing new. Whitehouse said individuals and small businesses can leave this to their software providers, that 70 per cent of UK internet traffic is already protected against the newly described risks, and that nobody should worry about their bank account. The government's advice was to keep devices updated; Prime Minister Andy Burnham said we should be "concerned" but not "alarmed".

The hard work falls on large organisations running bespoke systems, where the overhaul is, in Whitehouse's word, "much more invasive". Britain's deadline is the turn of the decade: the New York Times reports it as the end of 2030, the Guardian as 1 January 2031. The NSA wants a slightly faster transition. Google said in August it aims to finish updating Google Cloud by 2029; Microsoft said in June it had pulled its own deadline forward from 2033 to 2029.

## Why waiting isn't free

The reason to move before there is an emergency is that encrypted data can be stolen now and opened later. The NSA said it plainly: "Adversaries are already collecting encrypted information to decrypt once the capabilities become available." A medical record or a state secret intercepted today is still sensitive years from now.

Whether the undisclosed discoveries amount to a usable attack is genuinely unknown. Steven Murdoch of UCL said it was unclear; Catherine Mulligan of Imperial said encryption had not necessarily been broken, but that the window to prepare may be narrowing.

Meanwhile the NSA has asked OpenAI and Anthropic to pause cryptographic research and confine further work to small teams coordinating closely with the agency, and has been running its own AI-driven tests of cryptographic standards, whose results are secret. Everyone is being told to move faster on the strength of evidence they cannot see.
