<!-- PROFILE README: BlaZe08-Dev -->

<div align="center">

<img src="https://raw.githubusercontent.com/BlaZe08-Dev/BlaZe08-Dev/main/assets/profile-hero.svg" width="100%" alt="Animated dark operations-dashboard-inspired profile hero for Neelesh Malakar, featuring project status, engineering focus and activity panels" />

<br/>

**Think clearly. Build deliberately. Keep iterating.**

<p>
  <img src="https://komarev.com/ghpvc/?username=BlaZe08-Dev&style=flat-square&color=8DA697&label=PROFILE+VIEWS" alt="Profile views" />
  <a href="https://github.com/BlaZe08-Dev/MiniCloud"><img src="https://img.shields.io/badge/FLAGSHIP-MINICLOUD-8DA697?style=flat-square&logo=go&logoColor=black" alt="Flagship project MiniCloud" /></a>
</p>

<code>AI & DATA SCIENCE</code> &nbsp;·&nbsp; <code>SOFTWARE ENGINEERING</code> &nbsp;·&nbsp; <code>DISTRIBUTED SYSTEMS</code>

<br/>

<img src="https://capsule-render.vercel.app/api?type=rect&color=0:070708,50:8DA697,100:070708&height=2&section=header" width="100%" alt="" />

</div>

## ⟡ 00 — THE BUILDER'S LOG

I'm **Neelesh Malakar**, an AI & Data Science undergraduate who enjoys building practical software and understanding the systems underneath it.

My interests sit at the intersection of **backend engineering, distributed systems, full-stack development and applied AI**. I learn by shipping projects, investigating failure modes and improving the architecture—not just by collecting frameworks.

<div align="center">

<a href="mailto:neeleshmalakar@gmail.com"><img src="https://raw.githubusercontent.com/BlaZe08-Dev/BlaZe08-Dev/main/assets/links/email.svg" width="164" alt="Email: Write to me" /></a>
<a href="https://www.linkedin.com/in/neeleshmalakar/"><img src="https://raw.githubusercontent.com/BlaZe08-Dev/BlaZe08-Dev/main/assets/links/linkedin.svg" width="164" alt="LinkedIn: Work profile" /></a>
<a href="https://www.credly.com/users/neelesh-malakar"><img src="https://raw.githubusercontent.com/BlaZe08-Dev/BlaZe08-Dev/main/assets/links/credly.svg" width="164" alt="Credly: Certificates" /></a>
<a href="https://medium.com/@Neelesh08"><img src="https://raw.githubusercontent.com/BlaZe08-Dev/BlaZe08-Dev/main/assets/links/medium.svg" width="164" alt="Medium: What I write" /></a>
<a href="https://www.instagram.com/neels_archive/"><img src="https://raw.githubusercontent.com/BlaZe08-Dev/BlaZe08-Dev/main/assets/links/instagram.svg" width="164" alt="Instagram: Personal" /></a>

</div>

<table>
<tr><th width="340" align="left">CURRENT INTERESTS</th><th width="450" align="left">HOW I APPROACH BUILDING</th></tr>
<tr><td>Distributed systems &amp; backend architecture</td><td>Understand the constraints before choosing the design</td></tr>
<tr><td>AI integration &amp; developer tooling</td><td>Use AI where it adds measurable value</td></tr>
<tr><td>Full-stack applications</td><td>Build complete workflows, not disconnected screens</td></tr>
<tr><td>Systems thinking &amp; reliability</td><td>Test assumptions, document trade-offs and learn from failures</td></tr>
</table>

<blockquote>
  <strong>My engineering principle:</strong> Don't just make it work. Understand why it works, where it breaks, and what it takes to make it dependable.
</blockquote>

## ◉ 01 — THE CORE SYSTEM

<div align="center">

<a href="https://github.com/BlaZe08-Dev/MiniCloud">
  <img src="https://img.shields.io/badge/PROJECT-MINICLOUD-8DA697?style=for-the-badge&logo=go&logoColor=black" alt="MiniCloud" />
</a>
&nbsp;
<a href="https://github.com/BlaZe08-Dev/MiniCloud/releases/latest"><img src="https://img.shields.io/github/v/release/BlaZe08-Dev/MiniCloud?style=for-the-badge&logo=github&logoColor=8DA697&label=RELEASE&labelColor=151514&color=151514" alt="Latest MiniCloud release" /></a>
&nbsp;
<img src="https://img.shields.io/badge/STATUS-LEARNING%20%2F%20PRE--PRODUCTION-111111?style=for-the-badge" alt="Learning and pre-production status" />

### Distributed Job Execution Platform

**MiniCloud** is my individual Go-based project exploring the engineering realities of distributed job execution: coordination, worker capacity, durable state, leases, retries and recovery.

</div>

**What is implemented**
- A coordinator service that accepts jobs, registers workers, tracks heartbeats and dispatches attempts.
- Independent worker processes that pull and execute allowlisted tasks with bounded concurrency.
- PostgreSQL as the durable source of truth for jobs, attempts, workers and execution records.
- A CLI for job submission, status inspection, attempt history and worker-capacity monitoring.
- Round-robin placement across worker slots, bounded retries and lease-based attempt handling.
- TLS 1.3, scoped client tokens and mutual-TLS worker certificates, required for any listener beyond localhost.
- Rootless Docker isolation for approved container jobs.

**Animated architecture**

<div align="center">

<img src="https://raw.githubusercontent.com/BlaZe08-Dev/BlaZe08-Dev/main/assets/minicloud-architecture.svg" width="100%" alt="Animated MiniCloud architecture showing client submission, coordinator dispatch, worker execution and heartbeats, and PostgreSQL persistence" />

<sub>Moving packets illustrate job submission, worker dispatch, heartbeats, execution results and durable-state updates. This is the current topology, not a future-state design.</sub>

</div>

**Engineering note:** MiniCloud is a learning-oriented, pre-production system. It runs a single coordinator with no failover, and a job can run more than once after a crash, so its effects must be safe to repeat. Containers share the host kernel, so it should only run work you trust.

<div align="center">

[![Explore MiniCloud](https://img.shields.io/badge/EXPLORE%20REPOSITORY-ED3426?style=for-the-badge&logo=github&logoColor=black)](https://github.com/BlaZe08-Dev/MiniCloud)

</div>

## ⌘ 02 — PROJECT FIELDNOTES

My best solo work. [MiniCloud](#-01--the-core-system), my main project, has its own section above.

<!-- showcase:start -->
<div align="center">

<a href="https://github.com/BlaZe08-Dev/Harmoniq"><img src="https://raw.githubusercontent.com/BlaZe08-Dev/BlaZe08-Dev/main/assets/projects/harmoniq.svg" width="410" alt="Harmoniq: A music streaming web app with search, a play queue, playlists and a fullscreen player that takes its colours from the artwork." /></a>

<sub>TRY IT LIVE: <a href="https://harmoniq-yvun.onrender.com">Harmoniq ↗</a></sub>

</div>
<!-- showcase:end -->

## ▤ 03 — CONTRIBUTION TELEMETRY

<div align="center">

<img src="https://raw.githubusercontent.com/BlaZe08-Dev/BlaZe08-Dev/main/assets/contribution-graph.svg" width="100%" alt="Graph of my daily GitHub contributions over the last 30 days, with my all-time commit total" />

<img src="https://raw.githubusercontent.com/BlaZe08-Dev/BlaZe08-Dev/main/assets/commit-telemetry.svg" width="100%" alt="Animated telemetry showing GitHub-counted all-time commit contributions, refreshed every six hours" />

<sub>Both are counted from GitHub's contribution data and refresh every six hours.</sub>

</div>

## ⬡ 04 — THE ENGINEERING TOOLCHAIN

<div align="center">

<sub>TOOLS AND TECHNOLOGIES I'VE WORKED WITH THROUGH PROJECTS AND PRACTICE</sub>

<img src="assets/toolchain.svg" width="59%" align="top" alt="My toolchain drawn as a keyboard. Languages: Go, Python, TypeScript, JavaScript, Rust, Dart, C, Bash, HTML, CSS; Applications: React, Next.js, Vite, Tailwind, Node.js, Flask, FastAPI, Flutter, Firebase, Supabase; Systems: Postgres, Docker, Linux, Git, GitHub, Actions, Vercel, VS Code, scikit-learn, Vitest" /> <a href="https://gitbuddy-project.vercel.app/leaderboard"><img src="https://gitbuddy-project.vercel.app/api/card?user=BlaZe08-Dev" width="40%" align="top" alt="My GitBuddy card with my current rank, Pulse score, pull requests, commits and badges" /></a>

<code>GO</code> <code>PYTHON</code> <code>RUST</code> <code>FULL-STACK</code> <code>POSTGRESQL</code> <code>LINUX</code> <code>GIT</code>

</div>

## ≈ 05 — THE GITHUB KOI

<div align="center">

<img src="koi/pond.webp" width="100%" alt="Pixel-art koi swimming through a teal pond with lily pads, lotus flowers, reeds and stones, redrawn nightly from my public GitHub activity" />

<!-- koi-line:start -->
cruise today · 11-week streak · 2,806 contributions
<!-- koi-line:end -->

<sub>My activity sets its size, my languages set its colours, and a long streak unlocks its full form. Drawn nightly by <a href="https://github.com/yalongwastaken/git-koi">GitKoi</a>.</sub>

</div>

## ⎇ 06 — OPEN SOURCE CONTRIBUTIONS

<!-- open-source:start -->
**47 merged** across 24 projects · 5 in review

| Project | What I contributed | Status |
|:---|:---|:---|
| **[LiiV](https://github.com/AkshadGiri/LiiV)**<br/><sub>LiiV (Life Intelligence &amp; Integration Vault) is a personal data intelligence…</sub> | [Add Send again for failed webhook deliveries](https://github.com/AkshadGiri/LiiV/pull/31) | In review |
| **[AURA](https://github.com/CoderSoham345/Mumbai_commute-disruption)**<br/><sub>Real-time disruption analyzer for Mumbai's suburban trains and BEST buses.</sub> | [Add Copy Link to the station inspector](https://github.com/CoderSoham345/Mumbai_commute-disruption/pull/322) | In review |
| **[ScopeGate](https://github.com/Bappaditya-kuilya/ScopeGate)**<br/><sub>Least-privilege MCP gateway for AI agents (Rust): Cedar policy, Biscuit…</sub> | [Refresh stale line refs and review instructions](https://github.com/Bappaditya-kuilya/ScopeGate/pull/174) | In review |
| **[Annapurna](https://github.com/ShashankS1011/Annapurna)**<br/><sub>Your private, ad free Android recipe vault and kitchen assistant. Save recipes…</sub> | [Import recipe from a PDF file](https://github.com/ShashankS1011/Annapurna/pull/591) | In review |
| **[wirecheck](https://github.com/NAMAN-VERMA-02/wirecheck)**<br/><sub>Catches what AI coding agents get wrong in Python repos: made-up methods…</sub> | [Report duplicate Django urlpatterns path](https://github.com/NAMAN-VERMA-02/wirecheck/pull/787) | Merged<br/><sub>2&nbsp;Jan&nbsp;2027</sub> |
| **[wirecheck](https://github.com/NAMAN-VERMA-02/wirecheck)**<br/><sub>Catches what AI coding agents get wrong in Python repos: made-up methods…</sub> | [Warn when code renders a deleted template (WC203)](https://github.com/NAMAN-VERMA-02/wirecheck/pull/780) | Merged<br/><sub>2&nbsp;Jan&nbsp;2027</sub> |
| **[Sagad](https://github.com/ArulSrivastva/Sagad)** | [Add cloudflare dns connector](https://github.com/ArulSrivastva/Sagad/pull/221) | Merged<br/><sub>2&nbsp;Jan&nbsp;2027</sub> |
| **[AI-Context-Companion](https://github.com/vib3withsimran/AI-Context-Companion)**<br/><sub>Never lose your AI workflow. Seamlessly preserve context, code, decisions, and…</sub> | [Stop repeated captures from raising file versions](https://github.com/vib3withsimran/AI-Context-Companion/pull/245) | Merged<br/><sub>2&nbsp;Jan&nbsp;2027</sub> |
| **[AI-Context-Companion](https://github.com/vib3withsimran/AI-Context-Companion)**<br/><sub>Never lose your AI workflow. Seamlessly preserve context, code, decisions, and…</sub> | [Stop idle chat scans from retriggering the observer](https://github.com/vib3withsimran/AI-Context-Companion/pull/246) | Merged<br/><sub>2&nbsp;Jan&nbsp;2027</sub> |
| **[Kenri](https://github.com/SynthReaper/Kenri)**<br/><sub>A public benefits directory with private eligibility checks.</sub> | [Decide in-list checks when some values are unknown](https://github.com/SynthReaper/Kenri/pull/684) | Merged<br/><sub>2&nbsp;Jan&nbsp;2027</sub> |
| **[Kenri](https://github.com/SynthReaper/Kenri)**<br/><sub>A public benefits directory with private eligibility checks.</sub> | [Check expression depth in every parser function](https://github.com/SynthReaper/Kenri/pull/683) | Merged<br/><sub>2&nbsp;Jan&nbsp;2027</sub> |
| **[ScopeGate](https://github.com/Bappaditya-kuilya/ScopeGate)**<br/><sub>Least-privilege MCP gateway for AI agents (Rust): Cedar policy, Biscuit…</sub> | [Enforce max\_body\_bytes on the streamed body](https://github.com/Bappaditya-kuilya/ScopeGate/pull/140) | Merged<br/><sub>2&nbsp;Jan&nbsp;2027</sub> |

<details>
<summary>40 earlier contributions</summary>

| Project | What I contributed | Status |
|:---|:---|:---|
| **[polyspan](https://github.com/GEARdHAX/polyspan)**<br/><sub>A flexible email automation platform that connects Gmail, Google Sheets, and…</sub> | [Add lead discovery design note and threat model](https://github.com/GEARdHAX/polyspan/pull/83) | Merged<br/><sub>2&nbsp;Jan&nbsp;2027</sub> |
| **[knault](https://github.com/mohdaffan01/knault)**<br/><sub>Turn PDFs and large text into a simple interactive graph, with separate .md…</sub> | [Add keyboard navigation to the knowledge graph](https://github.com/mohdaffan01/knault/pull/77) | Merged<br/><sub>2&nbsp;Jan&nbsp;2027</sub> |
| **[ViLok](https://github.com/sazid63/ViLok)**<br/><sub>ViLok (Vibe-Locker) is my own lightweight, security-first programming language…</sub> | [Add exact polynomial interpolation prototype](https://github.com/sazid63/ViLok/pull/493) | Merged<br/><sub>1&nbsp;Jan&nbsp;2027</sub> |
| **[ScopeGate](https://github.com/Bappaditya-kuilya/ScopeGate)**<br/><sub>Least-privilege MCP gateway for AI agents (Rust): Cedar policy, Biscuit…</sub> | [Reject unsupported audit query filters](https://github.com/Bappaditya-kuilya/ScopeGate/pull/136) | Merged<br/><sub>1&nbsp;Jan&nbsp;2027</sub> |
| **[Blink](https://github.com/francescaClementine/Blink)**<br/><sub>Minimal 20-20-20 eye break reminder for X11/XFCE — C11, GTK3, full-screen…</sub> | [Prepare for F-Droid release](https://github.com/francescaClementine/Blink/pull/51) | Merged<br/><sub>1&nbsp;Jan&nbsp;2027</sub> |
| **[ViLok](https://github.com/sazid63/ViLok)**<br/><sub>ViLok (Vibe-Locker) is my own lightweight, security-first programming language…</sub> | [Bounded exact Kronecker product prototype](https://github.com/sazid63/ViLok/pull/418) | Merged<br/><sub>1&nbsp;Jan&nbsp;2027</sub> |
| **[kartuli](https://github.com/anipiro/kartuli)**<br/><sub>Small tools for Georgian text: transliteration, search across alphabets…</sub> | [Add moneyToWords for lari and tetri](https://github.com/anipiro/kartuli/pull/68) | Merged<br/><sub>1&nbsp;Jan&nbsp;2027</sub> |
| **[Annapurna](https://github.com/ShashankS1011/Annapurna)**<br/><sub>Your private, ad free Android recipe vault and kitchen assistant. Save recipes…</sub> | [Cover missing receiver and reminder cases](https://github.com/ShashankS1011/Annapurna/pull/562) | Merged<br/><sub>1&nbsp;Jan&nbsp;2027</sub> |
| **[Smart-Link-Intelligence](https://github.com/Kuldeeep18/Smart-Link-Intelligence)**<br/><sub>Behavior-aware smart link shortener with adaptive routing, visitor analytics…</sub> | [Enforce free plan expiry limit when updating links](https://github.com/Kuldeeep18/Smart-Link-Intelligence/pull/280) | Merged<br/><sub>1&nbsp;Jan&nbsp;2027</sub> |
| **[LeadOrbit](https://github.com/Kuldeeep18/LeadOrbit)** | [Let members and managers change their password in settings](https://github.com/Kuldeeep18/LeadOrbit/pull/1029) | Merged<br/><sub>1&nbsp;Jan&nbsp;2027</sub> |
| **[wirecheck](https://github.com/NAMAN-VERMA-02/wirecheck)**<br/><sub>Catches what AI coding agents get wrong in Python repos: made-up methods…</sub> | [Check names after a dotted module import](https://github.com/NAMAN-VERMA-02/wirecheck/pull/537) | Merged<br/><sub>1&nbsp;Jan&nbsp;2027</sub> |
| **[wirecheck](https://github.com/NAMAN-VERMA-02/wirecheck)**<br/><sub>Catches what AI coding agents get wrong in Python repos: made-up methods…</sub> | [Report await on a function that is not async](https://github.com/NAMAN-VERMA-02/wirecheck/pull/535) | Merged<br/><sub>1&nbsp;Jan&nbsp;2027</sub> |
| **[ScopeGate](https://github.com/Bappaditya-kuilya/ScopeGate)**<br/><sub>Least-privilege MCP gateway for AI agents (Rust): Cedar policy, Biscuit…</sub> | [Add approval filters and return the failed audit report](https://github.com/Bappaditya-kuilya/ScopeGate/pull/131) | Merged<br/><sub>1&nbsp;Jan&nbsp;2027</sub> |
| **[GrowthSent](https://github.com/kunalraha-ai/GrowthSent)**<br/><sub>Open-source customer support and business email infrastructure for founders and…</sub> | [Filter project cards by name or website](https://github.com/kunalraha-ai/GrowthSent/pull/108) | Merged<br/><sub>1&nbsp;Jan&nbsp;2027</sub> |
| **[fullstack-audit-skill](https://github.com/Kuldeeep18/fullstack-audit-skill)**<br/><sub>Claude skill that finds evidence-backed security vulnerabilities and frontend…</sub> | [Add a Django and DRF eval app with graders](https://github.com/Kuldeeep18/fullstack-audit-skill/pull/190) | Merged<br/><sub>31&nbsp;Dec&nbsp;2026</sub> |
| **[agentleak](https://github.com/Mayanknishad9/agentleak)**<br/><sub>Find the API keys your AI coding agent saved to disk, and wipe them. Scans…</sub> | [Read UTF-16 logs without a byte order mark](https://github.com/Mayanknishad9/agentleak/pull/133) | Merged<br/><sub>31&nbsp;Dec&nbsp;2026</sub> |
| **[NestNAS](https://github.com/Saransh-Jainbu/NestNAS)**<br/><sub>Self-hosted NAS and private cloud in one small Go program. Turn a laptop, old…</sub> | [Add Play Store icon, feature graphic and phone screenshots](https://github.com/Saransh-Jainbu/NestNAS/pull/149) | In review |
| **[pycode-intelligence-workbench](https://github.com/KartikeyG-world/pycode-intelligence-workbench)**<br/><sub>A Python code intelligence workbench for explainable time and space complexity…</sub> | [Model implicit async iteration and context manager exceptions](https://github.com/KartikeyG-world/pycode-intelligence-workbench/pull/350) | Merged<br/><sub>31&nbsp;Dec&nbsp;2026</sub> |
| **[fullstack-audit-skill](https://github.com/Kuldeeep18/fullstack-audit-skill)**<br/><sub>Claude skill that finds evidence-backed security vulnerabilities and frontend…</sub> | [Add Rust web backend support](https://github.com/Kuldeeep18/fullstack-audit-skill/pull/165) | Merged<br/><sub>31&nbsp;Dec&nbsp;2026</sub> |
| **[GrowthSent](https://github.com/kunalraha-ai/GrowthSent)**<br/><sub>Open-source customer support and business email infrastructure for founders and…</sub> | [Show the result range in conversation pagination](https://github.com/kunalraha-ai/GrowthSent/pull/52) | Merged<br/><sub>31&nbsp;Dec&nbsp;2026</sub> |
| **[pycode-intelligence-workbench](https://github.com/KartikeyG-world/pycode-intelligence-workbench)**<br/><sub>A Python code intelligence workbench for explainable time and space complexity…</sub> | [Propagate proven loop-control updates through local helper calls](https://github.com/KartikeyG-world/pycode-intelligence-workbench/pull/337) | Merged<br/><sub>31&nbsp;Dec&nbsp;2026</sub> |
| **[pycode-intelligence-workbench](https://github.com/KartikeyG-world/pycode-intelligence-workbench)**<br/><sub>A Python code intelligence workbench for explainable time and space complexity…</sub> | [Model exception suppression by source-defined context managers](https://github.com/KartikeyG-world/pycode-intelligence-workbench/pull/336) | Merged<br/><sub>31&nbsp;Dec&nbsp;2026</sub> |
| **[Annapurna](https://github.com/ShashankS1011/Annapurna)**<br/><sub>Your private, ad free Android recipe vault and kitchen assistant. Save recipes…</sub> | [Cover the full database migration from version 5 to 12](https://github.com/ShashankS1011/Annapurna/pull/455) | Merged<br/><sub>30&nbsp;Dec&nbsp;2026</sub> |
| **[SELLABLE](https://github.com/HarshDubey23/SELLABLE)**<br/><sub>Check whether an AI agent can buy from your online store. Also tests shopping…</sub> | [Add update, complete and cancel to ACP checkout sessions](https://github.com/HarshDubey23/SELLABLE/pull/539) | Merged<br/><sub>30&nbsp;Dec&nbsp;2026</sub> |
| **[Zorv](https://github.com/ishaanvaish06/Zorv)**<br/><sub>Zorv is a local-first, end-to-end encrypted P2P collaborative code and Markdown…</sub> | [Parse Markdown preview in a Web Worker](https://github.com/ishaanvaish06/Zorv/pull/192) | Merged<br/><sub>30&nbsp;Dec&nbsp;2026</sub> |
| **[CivicPulse](https://github.com/CoderSoham345/CivicPulse)**<br/><sub>CivicPulse is an open-source, map-first hyperlocal civic intelligence dashboard…</sub> | [Add copy-link share button to Incident Inspector](https://github.com/CoderSoham345/CivicPulse/pull/30) | Merged<br/><sub>29&nbsp;Dec&nbsp;2026</sub> |
| **[SELLABLE](https://github.com/HarshDubey23/SELLABLE)**<br/><sub>Check whether an AI agent can buy from your online store. Also tests shopping…</sub> | [Add a per-item price cap to missions (--max-item-price)](https://github.com/HarshDubey23/SELLABLE/pull/506) | Merged<br/><sub>29&nbsp;Dec&nbsp;2026</sub> |
| **[wirecheck](https://github.com/NAMAN-VERMA-02/wirecheck)**<br/><sub>Catches what AI coding agents get wrong in Python repos: made-up methods…</sub> | [Warn when a new broad except does nothing](https://github.com/NAMAN-VERMA-02/wirecheck/pull/467) | Merged<br/><sub>29&nbsp;Dec&nbsp;2026</sub> |
| **[Morphora](https://github.com/Arxana04/Morphora)**<br/><sub>Create and customize 3D anime characters in the browser.</sub> | [Join the chest lock to the hair above it](https://github.com/Arxana04/Morphora/pull/107) | Merged<br/><sub>28&nbsp;Dec&nbsp;2026</sub> |
| **[Morphora](https://github.com/Arxana04/Morphora)**<br/><sub>Create and customize 3D anime characters in the browser.</sub> | [Give two side tails their own hair pieces](https://github.com/Arxana04/Morphora/pull/102) | Merged<br/><sub>28&nbsp;Dec&nbsp;2026</sub> |
| **[wirecheck](https://github.com/NAMAN-VERMA-02/wirecheck)**<br/><sub>Catches what AI coding agents get wrong in Python repos: made-up methods…</sub> | [Stay silent when tests became parametrize cases](https://github.com/NAMAN-VERMA-02/wirecheck/pull/460) | Merged<br/><sub>28&nbsp;Dec&nbsp;2026</sub> |
| **[SELLABLE](https://github.com/HarshDubey23/SELLABLE)**<br/><sub>Check whether an AI agent can buy from your online store. Also tests shopping…</sub> | [Accept rupee-formatted --budget values](https://github.com/HarshDubey23/SELLABLE/pull/445) | Merged<br/><sub>28&nbsp;Dec&nbsp;2026</sub> |
| **[fullstack-audit-skill](https://github.com/Kuldeeep18/fullstack-audit-skill)**<br/><sub>Claude skill that finds evidence-backed security vulnerabilities and frontend…</sub> | [Add Ruby on Rails support](https://github.com/Kuldeeep18/fullstack-audit-skill/pull/114) | Merged<br/><sub>28&nbsp;Dec&nbsp;2026</sub> |
| **[wirecheck](https://github.com/NAMAN-VERMA-02/wirecheck)**<br/><sub>Catches what AI coding agents get wrong in Python repos: made-up methods…</sub> | [Warn when a test hides one with the same name](https://github.com/NAMAN-VERMA-02/wirecheck/pull/393) | Merged<br/><sub>28&nbsp;Dec&nbsp;2026</sub> |
| **[wirecheck](https://github.com/NAMAN-VERMA-02/wirecheck)**<br/><sub>Catches what AI coding agents get wrong in Python repos: made-up methods…</sub> | [Warn when a real body became a constant return](https://github.com/NAMAN-VERMA-02/wirecheck/pull/390) | Merged<br/><sub>28&nbsp;Dec&nbsp;2026</sub> |
| **[Kenri](https://github.com/SynthReaper/Kenri)**<br/><sub>A public benefits directory with private eligibility checks.</sub> | [Add 12-month eligibility timeline with reminders](https://github.com/SynthReaper/Kenri/pull/457) | Merged<br/><sub>27&nbsp;Dec&nbsp;2026</sub> |
| **[Kenri](https://github.com/SynthReaper/Kenri)**<br/><sub>A public benefits directory with private eligibility checks.</sub> | [Accept fractional numbers in sum() list members](https://github.com/SynthReaper/Kenri/pull/456) | Merged<br/><sub>27&nbsp;Dec&nbsp;2026</sub> |
| **[AURA](https://github.com/CoderSoham345/Mumbai_commute-disruption)**<br/><sub>Real-time disruption analyzer for Mumbai's suburban trains and BEST buses.</sub> | [Use singular and plural count labels correctly](https://github.com/CoderSoham345/Mumbai_commute-disruption/pull/90) | Merged<br/><sub>27&nbsp;Dec&nbsp;2026</sub> |
| **[Buttress](https://github.com/v3ravani/buttress)**<br/><sub>Keeps a Python codebase to its architecture rules and fixes violations.</sub> | [Honor --dry-run in interactive mode](https://github.com/v3ravani/buttress/pull/164) | Merged<br/><sub>27&nbsp;Dec&nbsp;2026</sub> |
| **[Vista.js](https://github.com/Mantitup-Org/vista)**<br/><sub>A React framework with Server Components and a Rust-backed build engine.</sub> | [Built-in middleware system](https://github.com/Mantitup-Org/vista/pull/15) | Merged<br/><sub>17&nbsp;Sep&nbsp;2026</sub> |

</details>
<!-- open-source:end -->

## ⚇ 07 — COLLABORATIVE PROJECTS

Built with teammates. My part is counted from each repository's commits and merged pull requests.

<!-- collaborative:start -->
| Project | What it does | My part |
|:---|:---|:---|
| **[BusTruth](https://github.com/BlaZe08-Dev/Where-is-my-bus)** · [Live](https://bustruth.onrender.com) | Audits a city's live bus feed and gives riders a reliability score for every route. | 59&nbsp;commits |
| **[Flakeprint](https://github.com/raunaksahahere/flakeprint)** | Finds tests that fail and then pass on unchanged code, and links each one to the CI runs behind it. | 14&nbsp;commits<br/>4&nbsp;merged&nbsp;PRs |
| **[CrimeIntel](https://github.com/BlaZe08-Dev/Crime-Intel)** | A Linux desktop workspace for investigators, with a relationship graph and a tamper-evident audit log. | 32&nbsp;commits |
| **[MigrationX](https://github.com/BlaZe08-Dev/MigrationX)** | Reads a PostgreSQL migration, then runs it in a disposable database to surface lock and rewrite risks before… | 19&nbsp;commits |
| **[Kavach Pay](https://github.com/raunaksahahere/kavachPay)** | A simulated UPI app that stops a suspicious payment and explains why in plain language. | 12&nbsp;commits |
| **[WebThreatDetection](https://github.com/raunaksahahere/webThreatDetection)** | Checks a suspicious link, message, e-mail or QR code and shows the evidence for every finding. | 1&nbsp;merged&nbsp;PR |
<!-- collaborative:end -->

<div align="center">

```bash
$ echo "Keep building. Keep questioning. Keep engineering."
```

<strong><code>[ SYSTEM STATUS: ALWAYS BUILDING ]</code></strong>

<img src="https://capsule-render.vercel.app/api?type=waving&color=0:ED3426,50:4E4D44,100:070708&height=110&section=footer" width="100%" alt="" />

</div>

<!-- END PROFILE README -->
