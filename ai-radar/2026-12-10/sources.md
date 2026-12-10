# Sources — AI Tech Radar, 10 December 2026 ("The Dismissal")

All figures are relayed from vendor announcements, analyst research and reputable secondary
coverage surfaced via web search, and are marked **"as reported"** in the brief. Several
source pages could not be fetched directly (the compile environment's network egress proxy
blocked them — e.g. `hpcwire.com` and `aiagentstore.ai` did not resolve from this session), so
specific figures — the RSA percentages, the "Red Hat AI 3.6" version label and its
OpenShell / AI-gateway / MCP-gateway feature set — should be reconciled against the primary
publications before republishing.

## The anchor — RSA 2027 ID IQ Report: most orgs can't revoke a compromised agent fast (7 Dec 2026)
- RSA Research: Nearly 80% of Organizations Need More than an Hour to Stop a Compromised Agent — via TT (press wire): https://via.tt.se/pressmeddelande/4676673/rsa-research-nearly-80percent-of-organizations-need-more-than-an-hour-to-stop-a-compromised-agent?publisherId=259167
- RSA Research: Nearly 80% … Need More than an Hour to Stop a Compromised Agent — STT Info: https://www.sttinfo.fi/tiedote/72568527/rsa-research-nearly-80percent-of-organizations-need-more-than-an-hour-to-stop-a-compromised-agent?publisherId=58763726
- RSA Research: Nearly 80% … Need More than an Hour to Stop a Compromised Agent — Ritzau: https://via.ritzau.dk/pressemeddelelse/15334222/rsa-research-nearly-80percent-of-organizations-need-more-than-an-hour-to-stop-a-compromised-agent?publisherId=90456
- Companies struggle to safely disable AI agents (RSA 2027 ID IQ Report; notes RSA did not define "AI agent" or "security incident", and RSA's commercial stake via Agent ID) — Techzine: https://www.techzine.eu/news/security/146285/companies-struggle-to-safely-disable-ai-agents/

## The product answer — Red Hat brings autonomous agents under enterprise control (8 Dec 2026)
- Red Hat Brings Autonomous AI Agents Under Enterprise Control with Red Hat AI 3.6 — AIwire / HPCwire (did not resolve from this session): https://www.hpcwire.com/aiwire/2026/12/08/red-hat-brings-autonomous-ai-agents-under-enterprise-control-with-red-hat-ai-3-6/
- Red Hat joins race to be 'air traffic controller' for AI agents (Dell'Oro's Mauricio Sanchez; MCP gateway; Moor Insights "isn't about agents acting on their own") — Network World: https://www.networkworld.com/article/4247825/red-hat-joins-race-to-be-air-traffic-controller-for-ai-agents.html
- Red Hat — Agentic AI (control how agents behave, what they can access) — Red Hat: https://www.redhat.com/en/products/ai/agentic
- Beyond container boundaries: kernel-level agent security in Red Hat OpenShift AI (OpenShell sandbox, NVIDIA Open Agent Safety) — Red Hat blog: https://www.redhat.com/en/blog/beyond-container-boundaries-kernel-level-agent-security-red-hat-openshift-ai-35
- Red Hat AI Q3 2026 — What's New / What's Next (AI Gateway: token tracking, budget/spend tracking, access policy and quota management) — Red Hat (PDF): https://www.redhat.com/rhdc/managed-files/Red-Hat-AI-Q3-2026-Whats-New-Whats-Next.pdf

## The corroboration — the revocation gap across 2026 surveys
- VB Pulse: Agentic Security and Identity Report, September 2026 (only 14% revoke within minutes; 30% shared-credential vs 9% per-agent identity slow/uncertain) — VentureBeat: https://venturebeat.com/vb-pulse-agentic-security-and-identity-report-september-2026
- 17 of 40 teams that say they enforce AI-agent permissions still share the credentials behind them — VentureBeat: https://venturebeat.com/ai/17-of-40-teams-that-say-they-enforce-ai-agent-permissions-still-share-the-credentials-behind-them
- More than two-thirds of organizations cannot clearly distinguish AI agent from human actions — Cloud Security Alliance: https://cloudsecurityalliance.org/articles/more-than-two-thirds-of-organizations-cannot-clearly-distinguish-ai-agent-from-human-actions
- AI agents keep access to company data after their work is done (Delinea policy adoption/enforcement report) — Help Net Security: https://www.helpnetsecurity.com/2026/10/02/delinea-ai-policy-adoption-enforcement-report/
- AI agents are outrunning enterprise security controls — Redmond Magazine: https://redmondmag.com/articles/2026/09/30/ai-agents-are-outrunning-enterprise-security-controls.aspx

## The context — the daily AI-agent record for 8 December 2026
- Daily AI Agent News — December 8, 2026 (Red Hat AI 3.6; Concept Operator; Hancom Agentic OS; RSA survey roundup) — aiagentstore.ai (did not resolve from this session): https://aiagentstore.ai/ai-agent-news/daily/2026-12-08
- AI Agents News — Week of December 9, 2026 — aiagentstore.ai: https://aiagentstore.ai/ai-agent-news/this-week

## The prior rung — the kill-switch gap already in the ledger
- Arkose Labs 2026 — 97% expect a material AI-agent-driven security incident within 12 months; only ~6% able to cut off a rogue agent within an hour — relayed from the radar's 28 Nov "The Stop-Cord" brief (radar ledger)
- State of AI Agent Security 2026 (Gravitee/OWASP) — 88% reported an AI-agent security incident in the past year — VentureBeat: https://venturebeat.com/security/most-enterprises-cant-stop-stage-three-ai-agent-threats-venturebeat-survey-finds

## The rails (background)
- EU AI Act — enforcement overview and timeline: https://artificialintelligenceact.eu/enforcement/
- EU AI Act — transparency rules (Article 50) and content-marking: https://artificialintelligenceact.eu/transparency-rules-article-50/
- EU regulatory framework for AI (penalties, high-risk regime; human oversight) — European Commission: https://digital-strategy.ec.europa.eu/en/policies/regulatory-framework-ai
- EU AI Act GPAI enforcement goes live (2 Aug 2026) — Cloud Security Alliance: https://labs.cloudsecurityalliance.org/research/csa-research-note-eu-ai-act-gpai-enforcement-20260803-csa-st/
- The Model Context Protocol specification — MCP blog: https://blog.modelcontextprotocol.io/
- Gartner: 40% of enterprise apps will feature task-specific AI agents by 2026: https://www.gartner.com/en/newsroom/press-releases/2025-08-26-gartner-predicts-40-percent-of-enterprise-apps-will-feature-task-specific-ai-agents-by-2026-up-from-less-than-5-percent-in-2025

## Context (background)
- AI release tracker, December 2026 (Anthropic next frontier-model pretraining reportedly delayed to January 2027) — nocode.mba: https://www.nocode.mba/ai-release-tracker/2026/12

## Owner-verified recurring facts (see ai-radar/verified_facts.json)
- Gartner — over 40% of agentic AI projects canceled by end of 2027: https://www.gartner.com/en/newsroom/press-releases/2025-06-25-gartner-predicts-over-40-percent-of-agentic-ai-projects-will-be-canceled-by-end-of-2027
- EU AI Act penalties up to €35M or 7% of global turnover: https://digital-strategy.ec.europa.eu/en/policies/regulatory-framework-ai

---

*Editorial framing — the "dismissal" allegory (a house that learned to hire servants in a
morning and discovered it could not put a bad one out before nightfall, so it gives every
servant its own key, names a hand at the gate with a recall timed in minutes, and takes the
market's cage and bolt while keeping the cord in its own hand and pulling it in a drill) — is
expressly the radar's own reading, not a sourced claim about any specific company beyond the
reported RSA and Red Hat findings. The RSA figures carry a caveat (RSA sells an Agent ID
product and did not define "AI agent" or "security incident"), and the "Red Hat AI 3.6"
version label and feature set are relayed from secondary coverage and should be reconciled
against Red Hat's own release notes before republishing.*
