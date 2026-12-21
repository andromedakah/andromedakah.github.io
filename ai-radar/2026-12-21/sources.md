# Sources — AI Tech Radar, 21 December 2026 ("The Same Stove")

All figures are relayed from vendor research, analyst surveys and reputable secondary coverage
surfaced via web search, and are marked **"as reported"** in the brief. Several primary pages could
not be fetched directly (the compile environment's network egress proxy blocked them — `openai.com`,
`mlq.ai`, `ppc.land`, `baklinko.com` and `explainx.ai` did not resolve from this session), so specific
figures — the 8.1×/4.9× frontier multiple, the 76%/38%/3% agentic-output trajectory, and the
per-feature usage splits — should be reconciled against OpenAI's primary report before republishing.

## The anchor — OpenAI Enterprise Signals: what frontier firms do differently (15 Dec 2026)
- Enterprise signals: What frontier firms are doing differently (OpenAI's primary report; did not resolve directly from this session): https://openai.com/signals/enterprise-data/
- Enterprise AI in 2027 (companion OpenAI index post, dated 15 Dec 2026; did not resolve directly): https://openai.com/index/enterprise-ai-in-2027/
- OpenAI says agents, not chat, now make 76% of its enterprise AI output (76% of output tokens agentic, up from 38% in May; 8.1× frontier gap up from 4.9×; did not resolve directly — relayed via search summary): https://ppc.land/openai-says-agents-not-chat-now-make-76-of-its-enterprise-ai-output/
- OpenAI Report: Agentic Tools Reach 76% of Enterprise Output Tokens (frontier firms = top 10% by output tokens/active user; typical = 45th–55th percentile): https://letsdatascience.com/news/openai-report-agentic-tools-reach-76-of-enterprise-output-to-1af486e7
- OpenAI says agents made 76% of enterprise output as top firms pull ahead (8.1× gap; agentic 76% of output; did not resolve directly): https://mlq.ai/news/openai-agentic-tools-hit-76-of-enterprise-output-as-gap-widens-to-81x/
- OpenAI says frontier firms now generate 8.1x more AI output tokens per user (frontier-gap figure): https://news.lavx.hu/article/openai-says-frontier-firms-now-generate-8-1x-more-ai-output-tokens-per-user
- OpenAI's enterprise AI report puts the frontier gap at 8.1x, and agents, not access, explain it (did not resolve directly — relayed via search summary): https://baklinko.com/article/openai-enterprise-ai-report-frontier-firms-8-1x-typical-firms-up-from-4-9x-agentic-products-76-percent-of-output-tokens-2027-agentic-enterprise/
- OpenAI: frontier firms use 8.1× the AI of typical ones (per-feature usage splits — agent browsing 7×, plugins 23% vs 6%, scheduled tasks 10% vs 5%; OpenAI internal 75% vs 15% vs 2%): https://news.sulat.com/2026/12/16/openai-enterprise-signals/

## The corroboration — adoption outruns the governance that makes agents trustworthy
- Deloitte — State of AI in the Enterprise 2026 (>3,200 leaders; ~74% plan agentic AI within two years; ~21% report mature governance; adoption outpacing oversight): https://www.deloitte.com/us/en/insights/industry/technology/technology-media-telecom-outlooks/software-industry-outlook.html
- Deloitte — Agentic AI strategy (Tech Trends 2026): https://www.deloitte.com/us/en/insights/topics/technology-management/tech-trends/2026/agentic-ai-strategy.html

## The market ships the kitchen — per-agent identity, least access, as product
- Google launches its Gemini agent for Workspace with support for Anthropic, OpenAI, and new "minis" for individual employees (Team minis each get a Workspace account + address name@agents.yourcompany.com, see only explicitly shared data; off by default for enterprises; Claude Opus 5.5 / Sonnet 5.5 on Google Cloud, OpenAI models to follow) — VentureBeat: https://venturebeat.com/orchestration/google-launches-its-gemini-agent-for-workspace-with-support-for-anthropic-openai-and-new-minis-for-individual-employees
- Bringing the Gemini agent to businesses everywhere — Google (blog): https://blog.google/company-news/inside-google/message-ceo/gemini-agent-expansion
- Gemini agent + "minis" for Google Workspace (9 Dec 2026) — 9to5Google: https://9to5google.com/2026/12/09/gemini-agent-google-workspace/

## The rails (background)
- EU AI Act — enforcement overview and timeline: https://artificialintelligenceact.eu/enforcement/
- EU AI Act — transparency rules (Article 50) and content-marking: https://artificialintelligenceact.eu/transparency-rules-article-50/
- Commission starts enforcing AI Act rules and new transparency requirements on 2 August — European Commission (Futurium): https://futurium.ec.europa.eu/ga/node/19670
- EU begins enforcing AI Act, putting AI models under the microscope — Help Net Security: https://www.helpnetsecurity.com/2026/08/04/eu-ai-act-enforcement/
- CDT Europe's AI Bulletin, December 2026 (Dec 2 milestones; many Member States have not yet designated supervisory authorities): https://cdt.org/insights/cdt-europes-ai-bulletin-december-2026/
- EU AI Act enforcement phase begins (Article 50(2) legacy-marking deadline 2 Dec 2026; high-risk Annex III → 2 Dec 2027) — WSGR: https://www.wsgr.com/en/insights/eu-ai-act-enforcement-phase-begins.html
- The Model Context Protocol specification — MCP blog: https://blog.modelcontextprotocol.io/
- Gartner: 40% of enterprise apps will feature task-specific AI agents by 2026: https://www.gartner.com/en/newsroom/press-releases/2025-08-26-gartner-predicts-40-percent-of-enterprise-apps-will-feature-task-specific-ai-agents-by-2026-up-from-less-than-5-percent-in-2025

## Context (background)
- AI release tracker, December 2026 (Anthropic next frontier-model pretraining reportedly delayed to January 2027) — nocode.mba: https://www.nocode.mba/ai-release-tracker/2026/12

## Owner-verified recurring facts (see ai-radar/verified_facts.json)
- Gartner — over 40% of agentic AI projects canceled by end of 2027: https://www.gartner.com/en/newsroom/press-releases/2025-06-25-gartner-predicts-over-40-percent-of-agentic-ai-projects-will-be-canceled-by-end-of-2027
- EU AI Act penalties up to €35M or 7% of global turnover: https://digital-strategy.ec.europa.eu/en/policies/regulatory-framework-ai

---

*Editorial framing — the "same stove" allegory (a City that gave every house the identical stove at
the identical rent and found, a year on, that one house fed a province off it while another warmed a
single pot, because the great house rebuilt the kitchen around the fire — moved the work onto it,
turned cooks into overseers, and gave every hand its own name, key and bell so the fire could be left
to run — while the middling house merely plugged in a better stove and cooked as before) — is
expressly the radar's own reading, and the deliberate resolution of its year-long "the model is a
rented stove" refrain, not a sourced claim about any specific company beyond the reported OpenAI,
Deloitte and Google findings. OpenAI's figures are telemetry from its own ChatGPT Enterprise
customers (output tokens, a usage proxy, not business outcomes), from a vendor with an interest in
agentic consumption, and "frontier firms" is OpenAI's own ranking; the direction is solid and the
precise 8.1× multiple directional. Some outlets diverge on the year-earlier agent share (1% vs 3%)
and cite an older, differently-based series (8.3× up from 2.6×); reconcile against OpenAI's primary
report before republishing.*
