# Sources — AI Tech Radar, 5 December 2026 ("The Sealed Hold")

All figures are relayed from vendor and government announcements, cryptography-firm analysis and
reputable secondary coverage surfaced via web search, and are marked **"as reported"** in the brief.
Several source pages could not be fetched directly (the compile environment's network egress proxy
blocked them), so specific details — the papers' exact content and Anthropic's wording, the signatory
list and the government phrasing, the NIST IR 8547 dates, and the readiness figure — should be
reconciled against the primary publications before republishing.

## The event — AI as cryptanalyst (Anthropic lattice-cryptography papers, ≈30 Nov–1 Dec 2026)
- "A complete nothingburger": Anthropic releases lattice cryptography research, says findings pose no practical threat today — The Block: https://www.theblock.co/news/ecosystems/2026-12-01-a-complete-nothingburger-anthropic-releases-lattice-cryptography-research-says-findings-pose-no-practical-threat-today-448218
- Anthropic's bombshell cryptography breakthrough is kind of fine, actually — MIT Technology Review: https://www.technologyreview.com/2026/12/01/1150237/anthropics-bombshell-cryptography-breakthrough-is-kind-of-fine-actually/
- Answering your questions about Anthropic's lattice cryptography results — Trail of Bits: https://blog.trailofbits.com/2026/12/01/answering-your-questions-about-anthropics-lattice-cryptography-results/
- Anthropic's lattice cryptography papers: what they mean for post-quantum security (ML-KEM FAQ) — Tenable: https://www.tenable.com/blog/anthropics-lattice-cryptography-papers-what-they-mean-for-post-quantum-security
- Anthropic finds theoretical quantum attack on lattice encryption — AI Weekly: https://aiweekly.co/alerts/anthropic-finds-theoretical-quantum-attack-on-lattice-encryption
- Anthropic's Claude finds theoretical quantum attack on lattice cryptography — CyberInsider: https://cyberinsider.com/anthropic-claude-quantum-algorithm-post-quantum-cryptography/
- Anthropic's AI finds a quantum shortcut against post-quantum encryption math — Crypto Briefing: https://cryptobriefing.com/anthropic-ai-lattice-encryption-quantum-attack/
- What Is Lattice-Based Cryptography? Inside Post-Quantum Security (background) — Decrypt: https://decrypt.co/resources/what-is-lattice-based-cryptography-inside-post-quantum-security

## The response — the eight-company joint statement + U.S. government guidance (2 Dec 2026)
- Joint statement on transition to post-quantum cryptography (primary; Amazon, Anthropic, Apple, Cloudflare, Google, Microsoft, OpenAI, Oracle) — OpenAI: https://openai.com/index/joint-statement-post-quantum-cryptography/
- Anthropic, Microsoft and others urge post-quantum encryption push (NSA warning) — CNBC: https://www.cnbc.com/2026/12/03/tech-microsoft-anthropic-quantum-crypto-nsa-warning.html
- Feds: AI firms disclosed 'recent discoveries' on cryptography; NSA wants quicker move to quantum resistance — The Record: https://therecord.media/cisa-oncd-nsa-cryptography-warnings-quantum-resistance-guidance
- Google, Microsoft, OpenAI and Anthropic back CISA call for post-quantum encryption — Cybersecurity News: https://cybersecuritynews.com/cisa-call-for-post-quantum-encryption/
- Anthropic, OpenAI, Google and other tech giants back US' quantum-safe encryption push — Interesting Engineering: https://interestingengineering.com/ai-robotics/tech-giants-back-quantum-resistant-encryption
- Microsoft, Google, Anthropic, Amazon, OpenAI and more back urgent shift to post-quantum cryptography — Windows Report: https://windowsreport.com/microsoft-google-anthropic-amazon-openai-and-more-back-urgent-shift-to-post-quantum-cryptography/
- Big Tech backs faster post-quantum cryptography move — CloudNews: https://cloudnews.tech/joint-statement-post-quantum-cryptography-amazon-apple-google-microsoft-openai-anthropic/

## The clock — NIST timelines and "harvest now, decrypt later"
- NIST IR 8547 (Transition to Post-Quantum Cryptography Standards) and the 2030 deprecation / 2035 disallowance dates — NIST CSRC: https://csrc.nist.gov/pubs/ir/8547/ipd
- Post-quantum migration exposes what CIOs can't see or change (deprecation/disallowance timelines; high-priority federal systems earlier) — TechTarget: https://techtarget.com/news/post-quantum-migration-exposes-what-cios-cant-see-or-change/874916
- Harvest Now, Decrypt Later: Enterprise PQC Migration Gap — Cloud Security Alliance: https://labs.cloudsecurityalliance.org/research/csa-research-note-pqc-harvest-now-decrypt-later-enterprise-2/
- Q-Day Clock: Enterprise Post-Quantum Migration Imperative (IBM/CSA readiness ~25/100 of 750 executives) — Cloud Security Alliance: https://labs.cloudsecurityalliance.org/research/strategic-post-quantum-cryptography-migration-enterprise-roa/
- Gartner: the quantum threat is already behind schedule — TechRadar Pro: https://www.techradar.com/pro/gartner-the-quantum-threat-is-already-behind-schedule
- Enterprises aren't moving fast enough on post-quantum cryptography preparations — ITPro: https://www.itpro.com/uk/security/enterprises-arent-moving-fast-enough-on-post-quantum-cryptography-preparations-harvest-now-decrypt-later-attacks-mean-it-could-cost-them
- Preparing for Q-Day (post-quantum security) — PwC: https://www.pwc.com/gx/en/issues/cybersecurity/preparing-for-q-day.html

## The standards you migrate to (background)
- NIST releases first 3 finalized post-quantum encryption standards — FIPS 203 (ML-KEM), 204 (ML-DSA), 205 (SLH-DSA): https://www.nist.gov/news-events/news/2024/08/nist-releases-first-3-finalized-post-quantum-encryption-standards
- NIST Post-Quantum Cryptography project (overview): https://csrc.nist.gov/projects/post-quantum-cryptography

## Prior rails (background)
- AI Tech Radar — 22 September 2026, "The Foundation" (model commoditization; infrastructure lock-in): ../2026-09-22/index.html
- EU AI Act — up-to-date developments and analyses: https://artificialintelligenceact.eu/
- The 2026-07-28 MCP Specification — Model Context Protocol blog: https://blog.modelcontextprotocol.io/posts/2026-07-28/

## Owner-verified recurring facts (see ai-radar/verified_facts.json)
- Gartner — over 40% of agentic AI projects canceled by end of 2027: https://www.gartner.com/en/newsroom/press-releases/2025-06-25-gartner-predicts-over-40-percent-of-agentic-ai-projects-will-be-canceled-by-end-of-2027
- EU AI Act penalties up to €35M or 7% of global turnover: https://digital-strategy.ec.europa.eu/en/policies/regulatory-framework-ai

---

*Editorial framing — the "sealed hold" allegory (an unpickable strongbox lock found to have a
theoretical seam in the same tide the guild and admiralty post a faster re-forging calendar; the
captain must inventory the hold, re-lock the long-lived secrets first against a dated key, and keep
every lock a fitting he can change) — is expressly the radar's own reading, not a sourced claim about
any specific company beyond the reported Anthropic, eight-company, government and NIST facts. The
threat described is theoretical: the brief states plainly that the lock holds tonight and that the
urgency is driven by "harvest now, decrypt later," not by any practical break of deployed encryption.*
