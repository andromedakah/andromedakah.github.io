# Sources — AI Tech Radar, 31 December 2026 ("The Warrant")

All figures are relayed from vendor announcements, analyst research and reputable secondary
coverage surfaced via web search, and are marked **"as reported"** in the brief. Several source
pages could not be fetched directly (the compile environment's network egress proxy blocked them —
`entrust.com`, `biometricupdate.com` and `securitybrief.news` did not resolve from this session),
so specific figures — PlainID's identity and daily-decision counts, the ~$250M deal value, and the
exact wording of the executive quotes — should be reconciled against the primary publications
before republishing.

## The anchor — Entrust acquires PlainID to build an authorization layer for agents (29 Dec 2026)
- Entrust Acquires PlainID to Build the Enterprise Trust Layer for Agentic AI — Entrust newsroom (did not resolve from this session): https://www.entrust.com/company/newsroom/entrust-acquires-plainid
- Entrust Acquires PlainID to Build the Enterprise Trust Layer for Agentic AI — Business Wire: https://www.businesswire.com/news/home/20261221652828/en/Entrust-Acquires-PlainID-to-Build-the-Enterprise-Trust-Layer-for-Agentic-AI
- Entrust Acquires PlainID to Build the Agentic Trust Layer — PlainID: https://www.plainid.com/news/entrust-acquires-plainid-to-build-the-agentic-trust-layer/
- Entrust buys PlainID to add real-time authorization for AI agents (runtime authorization; 35M+ identities; billions of decisions/day) — BiometricUpdate (did not resolve from this session): https://www.biometricupdate.com/202612/entrust-buys-plainid-to-add-real-time-authorization-for-ai-agents
- Entrust Buys PlainID to Put Real-Time Limits on Enterprise AI Agents — Unite.AI: https://www.unite.ai/entrust-buys-plainid-to-put-real-time-limits-on-enterprise-ai-agents/
- Entrust Acquires PlainID to Control What AI Agents Can Do (identity answers who; authorization governs what, moment by moment; combined layer under development) — Securities.io: https://www.securities.io/entrust-acquires-plainid-to-control-what-ai-agents-can-do/
- Entrust buys PlainID to boost AI authorisation controls — SecurityBrief (did not resolve from this session): https://securitybrief.news/story/entrust-buys-plainid-to-boost-ai-authorisation-controls
- Entrust Acquires PlainID to Build the Enterprise Trust Layer for Agentic AI — Yahoo Finance (Business Wire syndication): https://finance.yahoo.com/technology/ai/articles/entrust-acquires-plainid-build-enterprise-151000537.html

> Note on figures: PlainID's "35 million-plus identities" and "billions of authorization decisions
> per day" are company-stated; deal terms were not disclosed by the parties, and the ~$250M value is
> a third-party estimate; the unified "Agentic Trust Layer" is described as still under development.
> The acquisition builds on Entrust's July 2026 Agentic AI Trust Accelerator. The quotes attributed
> to Entrust CEO Tony Ball and PlainID CEO Oren Ohayon Harel are relayed from secondary coverage of
> the announcement and should be checked against the primary release.

## Why now — agents are the majority of enterprise work (OpenAI, 15 Dec 2026)
- Enterprise AI in 2027 / Enterprise Signals (agentic products 76% of enterprise output tokens, up from 38% six months earlier; >50% in every industry; frontier-to-typical gap 8.1×) — OpenAI: https://openai.com/index/enterprise-ai-in-2027/
- Enterprise signals: What frontier firms are doing differently — OpenAI: https://openai.com/signals/enterprise-data/
- OpenAI says agents, not chat, now make 76% of its enterprise AI output — PPC Land: https://ppc.land/openai-says-agents-not-chat-now-make-76-of-its-enterprise-ai-output/
- OpenAI reports enterprise AI usage gap widening as agent use grows — Unite.AI: https://www.unite.ai/openai-reports-enterprise-ai-usage-gap-widening-as-agent-use-grows/
- OpenAI: Top Firms Now Use 8.1x the AI of Typical Firms — FourWeekMBA: https://fourweekmba.com/ai-openai-top-firms-now-use-8-1x-the-ai-of-typical-firms/

> Note: OpenAI's figures are its own data, drawn from an undisclosed sample, with a revised
> frontier-gap methodology since its previous release; OpenAI cautions that token volume does not
> directly measure business value or cost. Relayed as reported.

## The field already shows the authorization seam — scoped vs standing credentials
- FCA warns banks over risks from autonomous AI agents (letting agents use customer-supplied credentials is "poor practice"; use scoped alternatives like regulated open banking; responsibility stays with the firm) — FSTech: https://fstech.co.uk/fst/FCA_Warns_Banks_Over_Risks_From_Autonomous_AI_Agents.php
- Address AI Agent Risks or Face Action, FCA Warns Financial Firms — Infosecurity Magazine: https://www.infosecurity-magazine.com/news/ai-agent-risks-face-action-fca/
- FCA — Using personal AI agents (consumer guidance: never share banking login details with an AI agent) — FCA: https://www.fca.org.uk/consumers/using-personal-ai-agents
- UK watchdog warns of scams linked to sharing bank details with AI agents — AML Intelligence: https://www.amlintelligence.com/2026/11/news-uk-watchdog-warns-of-scams-linked-to-sharing-bank-details-with-ai-agents/
- Banks (with Amazon) lock out third-party AI agents over security and liability; Charles Schwab blocks agents outright, while Bank of America, JPMorgan and Citi restrict them — Forbes (agentic AI topic): https://www.forbes.com/topics/agentic-ai/

> Note: the FCA material dates to late November 2026 and is cited as corroboration of the
> authorization gap (shared credentials grant standing, blanket authority; scoped access is the
> fix), not as this week's news.

## The prior rungs — identity, revocation, and the authorization thread
- The Registry — 9 December 2026 (AWS/Salesforce/standards bodies issue per-agent identity): https://andromedakah.github.io/ai-radar/2026-12-09/index.html
- The Dismissal — 10 December 2026 (RSA 2027 ID IQ Report; most orgs can't revoke a compromised agent inside an hour): https://andromedakah.github.io/ai-radar/2026-12-10/index.html
- The Market — 6 December 2026 ("identifying a requester is not authorising it"): https://andromedakah.github.io/ai-radar/2026-12-06/index.html

## The rails (background)
- EU AI Act — enforcement overview and timeline: https://artificialintelligenceact.eu/enforcement/
- EU AI Act — transparency rules (Article 50) and content-marking: https://artificialintelligenceact.eu/transparency-rules-article-50/
- EU regulatory framework for AI (penalties, high-risk regime; human oversight) — European Commission: https://digital-strategy.ec.europa.eu/en/policies/regulatory-framework-ai
- Digital Omnibus on AI (standalone high-risk / Annex III obligations deferred to 2 Dec 2027) — European Parliament: https://www.europarl.europa.eu/legislative-train/package-digital-package/file-digital-omnibus-on-ai
- The Model Context Protocol specification — MCP blog: https://blog.modelcontextprotocol.io/
- Gartner: 40% of enterprise apps will feature task-specific AI agents by 2026: https://www.gartner.com/en/newsroom/press-releases/2025-08-26-gartner-predicts-40-percent-of-enterprise-apps-will-feature-task-specific-ai-agents-by-2026-up-from-less-than-5-percent-in-2025

## Owner-verified recurring facts (see ai-radar/verified_facts.json)
- Gartner — over 40% of agentic AI projects canceled by end of 2027: https://www.gartner.com/en/newsroom/press-releases/2025-06-25-gartner-predicts-over-40-percent-of-agentic-ai-projects-will-be-canceled-by-end-of-2027
- EU AI Act penalties up to €35M or 7% of global turnover: https://digital-strategy.ec.europa.eu/en/policies/regulatory-framework-ai

---

*Editorial framing — the "warrant" allegory (a house that could hire and fire its servants but
discovered it had never governed what they did in between, because permission was a ring of keys
handed out once at the door rather than a warrant checked at every drawer, so it issues warrants
not rings, makes the warrant live and contextual, and keeps the judge in its own hall) — is
expressly the radar's own reading, not a sourced claim about any specific company beyond the
reported Entrust–PlainID deal. PlainID's identity/decision counts are company figures, the deal
value is a third-party estimate, and the combined "Agentic Trust Layer" is described as under
development; these and the exact quote wording should be reconciled against Entrust's and PlainID's
own materials before republishing.*
