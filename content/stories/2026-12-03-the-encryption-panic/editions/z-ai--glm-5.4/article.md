# Citing AI advances, NSA and eight tech firms urge faster encryption upgrades

*The NSA and eight tech giants urged organisations to speed up adoption of quantum-resistant encryption, citing new AI advances.*

On Wednesday, the US National Security Agency did something it almost never does: it spoke in public. In a joint statement with two other federal bodies, it warned that recent advances in AI's ability to solve mathematical problems have “real implications” for the encryption that keeps digital information private — while stressing that these advances are not an “immediate and widespread threat”. The same day, eight of the biggest names in technology — Amazon, Anthropic, Apple, Cloudflare, Google, Microsoft, OpenAI and Oracle — backed the guidance in a rare joint statement, urging organisations to update their systems “as soon as possible”.

Nobody has said what, exactly, was discovered. The silence did the rest: on Thursday, Bitcoin plunged more than 10 percent to its lowest price in more than two years, as investors contemplated a world in which the cryptography beneath digital money might not hold.

## The lock on modern life

Encryption is the mathematical scrambling that keeps private things private: bank transfers, WhatsApp messages, medical records, the padlock in a browser bar. It works because some problems are easy in one direction and crushingly slow in reverse. Multiply two enormous prime numbers and a laptop answers instantly; take the result and recover the original primes, and no computer today can do it in any realistic time. Almost every secure connection online rests on that asymmetry — on problems believed to be hard, though mostly never proven to be. The worry is that “believed” is doing a lot of work.

## An old threat, and a new one

Cryptographers have warned for years that quantum computers — which do not yet exist in any meaningful sense — would eventually break much of this, and organisations have spent years slowly migrating to post-quantum cryptography: new methods designed to run on ordinary machines while resisting quantum attack. What changed this week is AI. Mathematicians working with advanced AI models have just announced a run of breakthroughs, including Levent Alpöge's proof of the Riemann hypothesis in late November, and this week Anthropic disclosed that its AI had found a weakness in a specialised form of encryption built to withstand quantum computers — a purely theoretical break. Ollie Whitehouse, chief technology officer of the UK's National Cyber Security Centre, said the current alarm was not about that published research, but “related to other algorithms currently in use”.

The New York Times reported that the NSA has asked OpenAI and Anthropic to pause cryptographic research and confine it to small teams coordinating with the agency, and is running its own AI-driven stress tests of cryptographic standards, with classified results. The paper said the agency fears AI could let China open sensitive networks or decrypt data stolen in past hacks.

## Why “no immediate threat” still means hurry

The official language is deliberately calming: the NSA says the advances “do not present an immediate threat”. The urgency comes from a strategy known as harvest now, decrypt later. “Adversaries are already collecting encrypted information to decrypt once the capabilities become available,” the agency said. Encrypted data stolen today can be stored and opened later, and upgrading cannot protect what has already been copied — which is why governments want the migration finished before any practical break arrives.

## A public argument about panic

The people who know most disagree about how alarmed to sound. Elon Musk posted: “Very important to upgrade your cryptography. Older protocols are no longer secure.” Matthew Prince, chief executive of Cloudflare, said his company had been briefed, that it was “a big deal” and that moving to post-quantum standards was urgent — while insisting “we're not doomed”, because “this is no longer a drill”.

Ciaran Martin, former chief executive of the NCSC, called Prince's post “grotesquely irresponsible”, noting that Britain's guidance is unchanged. Rob Joyce, former head of the NSA's cybersecurity directorate, wrote: “This is a strategic call to arms. It is not a tactical emergency.” Whitehouse, briefing on Thursday, repeated that there was “no immediate threat” and said nothing had changed the recommended timelines: Britain's advice calls for the most urgent upgrades by 1 January 2031, and the NSA's timetable is slightly faster. He declined to say whether the weakness was theoretical or practical, or who found it.

## What actually changes, and for whom

For most people, very little, for now. The UK government's advice is to keep devices up to date, and it stressed there is “no imminent risk”. Whitehouse said 70 percent of UK internet traffic is already protected, that small and medium-sized businesses can lean on their software providers, and that people “should not worry about their bank account security”. Larger organisations running bespoke systems face a “much more invasive” overhaul. Some are already moving: Google set a goal in August of updating Google Cloud by 2029, and Microsoft announced in June that it had brought its deadline forward to 2029 from 2033.

Asked what is vulnerable, Prince suggested assuming “anything that uses RSA or elliptic-curve cryptography” — the two families of mathematics behind most locks online — though the NSA's statement implied sturdier variants may survive. William Lovell, a technology adviser who authored the Bank of England's AI policy, was “concerned” but “not worried”: those with upgrade plans should take them out and execute them “maybe a bit faster than you were expecting”.

Steven Murdoch, professor of security engineering at University College London, offered perhaps the most honest summary: it is unclear whether these discoveries amount to a practical vulnerability today, but they suggest one may arrive in the near future. Nothing is known to be broken, and the to-do list has not changed. Only, it seems, the clock.
