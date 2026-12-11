# Sources — AI Tech Radar, 11 December 2026 ("The Empty Hand")

All figures are relayed from vendor announcements and reputable secondary coverage surfaced
via web search, and are marked **"as reported"** in the brief. The primary Google Cloud blog
resolved directly from this session; several other source pages did not (the compile
environment's network egress proxy blocked them — e.g. `betanews.com`, `dev.to`, `techzine.eu`,
`hp.com`, `technology.org`, `moorinsightsstrategy.com` and `aiagentstore.ai` did not resolve), so
specific figures — the "minis" feature set, availability dates, and HP's containment claims —
should be reconciled against the primary publications before republishing.

## The anchor — Google opens the Gemini agent to every business and ships "minis" (9 Dec 2026)
- What's new with the Gemini agent (phased global rollout from 9 Dec 2026; personal + team "minis" in preview, rolling out over ~10 days; team minis get a verified corporate identity, a Workspace account and an email `name@agents.yourcompany.com`; zero default access — "no default access to private emails, chats, or files," sees only what you "explicitly share"; visible agent badge, fully auditable, designated human owner, scoped least-privilege access, human approval checkpoints before sensitive actions; Claude Opus 5.5 and Sonnet 5.5 available today, OpenAI models "next week"; optimized for Gemini 4 Neon, routing across Argon/Hydrogen; Thomas Kurian quote) — Google Cloud blog (resolved): https://cloud.google.com/blog/products/ai-machine-learning/whats-new-gemini-agent
- Google opens Gemini agent to every business, adds minis — BetaNews (did not resolve from this session): https://betanews.com/article/google-gemini-agent-every-business-minis/
- Google Rolls Out Gemini Agent Worldwide and Adds 'Minis', AI Coworkers With Their Own Email — Technology.org (did not resolve from this session): https://www.technology.org/2026/12/10/google-gemini-agent-global-rollout-minis-ai-coworkers-workspace/
- Google rolls out Gemini agent with specialised AI colleagues (with their own email address) — ITdaily (did not resolve from this session): https://itdaily.com/blogs/software/google-gemini-agent-worldwide-rollout-businesses/
- Gemini Enterprise Agent Platform (overview) — Wikipedia: https://en.wikipedia.org/wiki/Gemini_Enterprise_Agent_Platform

## The analyst framing — "workers, not digital assistants"
- Google Minis Prove Enterprise Agents Are Becoming Workers, Not Digital Assistants — Moor Insights & Strategy (did not resolve from this session): https://moorinsightsstrategy.com/field-notes/google-minis-prove-enterprise-agents-are-becoming-workers-not-digital-assistants/
- 0 default access: Gemini minis get real identities — DEV Community (did not resolve from this session): https://dev.to/frankchu/0-default-access-gemini-minis-get-real-identities-12be

## The silicon mirror — HP Wolf for AI confines each agent to a hardware sandbox (9 Dec 2026)
- HP Wolf for AI confines AI agents to a hardware sandbox (each agent in its own hardware-enforced micro-VM below the OS; discovers local AI apps, agents, models, skills and MCP servers; prompt protection; James Wright, HP VP of Personal Systems Security Solutions — sandbox isolation + kill switch as final safeguard; Community Edition free, full version 2027) — Techzine (did not resolve from this session): https://www.techzine.eu/news/security/146467/hp-wolf-for-ai-confines-ai-agents-to-a-hardware-sandbox/
- HP Launches HP Wolf for AI to Contain Rogue Agents and Shine a Light on Shadow AI — Finviz / press release: https://finviz.com/news/431879/hp-launches-hp-wolf-for-ai-to-contain-rogue-agents-and-shine-a-light-on-shadow-ai
- HP Wolf AI Security (product page) — HP (did not resolve from this session): https://www.hp.com/us-en/ai-solutions/wolf-ai-security.html

## The context — the daily AI-agent record for 9–10 December 2026
- AI Agents News — Week of December 10, 2026 (Google Gemini agent GA + minis; HP Wolf for AI; IBM–AWS Transformation Group; Attio always-on agents) — aiagentstore.ai (did not resolve from this session): https://aiagentstore.ai/ai-agent-news/this-week
- AI Daily Digest December 10, 2026: Google Ships Agent Coworkers … — DEV Community (did not resolve from this session): https://dev.to/hiroki-ii-ai/ai-daily-digest-december-10-2026-google-ships-agent-coworkers-nvidias-damaging-10-q-codex-gec

## The prior rung — the Dismissal and the revocation gap (radar ledger, 10 Dec / 7 Dec)
- RSA 2027 ID IQ Report (7 Dec 2026): 78.6% of organisations need an hour or more to revoke a compromised AI agent's access, or cannot; 6% within the hour (Gravitee); shared-credential shops slow/uncertain 30% vs 9% per-agent identity (VentureBeat) — relayed from the radar's 10 December "The Dismissal" brief and ledger
- VB Pulse: Agentic Security and Identity Report, September 2026 (14% revoke within minutes; 30% shared-credential vs 9% per-agent identity) — VentureBeat: https://venturebeat.com/vb-pulse-agentic-security-and-identity-report-september-2026

## The rails (background)
- EU AI Act — enforcement overview and timeline: https://artificialintelligenceact.eu/enforcement/
- EU AI Act — transparency rules (Article 50) and content-marking: https://artificialintelligenceact.eu/transparency-rules-article-50/
- EU regulatory framework for AI (penalties, high-risk regime; human oversight) — European Commission: https://digital-strategy.ec.europa.eu/en/policies/regulatory-framework-ai
- EU AI Act GPAI enforcement goes live (2 Aug 2026) — Cloud Security Alliance: https://labs.cloudsecurityalliance.org/research/csa-research-note-eu-ai-act-gpai-enforcement-20260803-csa-st/
- The Model Context Protocol specification — MCP blog: https://blog.modelcontextprotocol.io/
- Gartner: 40% of enterprise apps will feature task-specific AI agents by 2026: https://www.gartner.com/en/newsroom/press-releases/2025-08-26-gartner-predicts-40-percent-of-enterprise-apps-will-feature-task-specific-ai-agents-by-2026-up-from-less-than-5-percent-in-2025

## Owner-verified recurring facts (see ai-radar/verified_facts.json)
- Gartner — over 40% of agentic AI projects canceled by end of 2027: https://www.gartner.com/en/newsroom/press-releases/2025-06-25-gartner-predicts-over-40-percent-of-agentic-ai-projects-will-be-canceled-by-end-of-2027
- EU AI Act penalties up to €35M or 7% of global turnover: https://digital-strategy.ec.europa.eu/en/policies/regulatory-framework-ai

---

*Editorial framing — the "empty hand" allegory (a house that spent a year taking keys away and
is now handed a servant who arrives owning nothing, whose task is to keep the hand empty and
fill it one key at a time rather than press the whole ring into it for convenience) — is
expressly the radar's own reading, not a sourced claim about any specific company beyond the
reported Google and HP findings. Google's "minis" are in preview (not general availability),
rolling out over ~10 days, with rollout order and native Microsoft Entra ID support still in
flight; HP's containment claims are vendor assertions. The primary Google Cloud blog resolved
directly; other pages are relayed from search results and secondary coverage and should be
reconciled against the primaries before republishing.*
