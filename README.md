<!-- PROFILE README: BlaZe08-Dev -->

<div align="center">

<img src="https://raw.githubusercontent.com/BlaZe08-Dev/BlaZe08-Dev/main/assets/profile-hero.svg" width="100%" alt="Animated dark operations-dashboard-inspired profile hero for Neelesh Malakar, featuring project status, engineering focus and activity panels" />

<br/>

**Think clearly. Build deliberately. Keep iterating.**

<p>
  <a href="https://github.com/BlaZe08-Dev"><img src="https://img.shields.io/badge/GITHUB-BlaZe08--Dev-8DA697?style=flat-square&logo=github&logoColor=black" alt="GitHub" /></a>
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

| CURRENT INTERESTS | HOW I APPROACH BUILDING |
|:---|:---|
| Distributed systems & backend architecture | Understand the constraints before choosing the design |
| AI integration & developer tooling | Use AI where it adds measurable value |
| Full-stack applications | Build complete workflows, not disconnected screens |
| Systems thinking & reliability | Test assumptions, document trade-offs and learn from failures |

<blockquote>
  <strong>My engineering principle:</strong> Don't just make it work. Understand why it works, where it breaks, and what it takes to make it dependable.
</blockquote>

## ◉ 01 — THE CORE SYSTEM

<div align="center">

<a href="https://github.com/BlaZe08-Dev/MiniCloud">
  <img src="https://img.shields.io/badge/PROJECT-MINICLOUD-8DA697?style=for-the-badge&logo=go&logoColor=black" alt="MiniCloud" />
</a>
&nbsp;
<img src="https://img.shields.io/badge/RELEASE-v1.1.0-151514?style=for-the-badge&logo=github&logoColor=8DA697" alt="Version 1.1.0" />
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
- Assignment-based round-robin and FIFO-pull dispatch policies, bounded retries and lease-based attempt handling.

**Animated architecture**

<div align="center">

<img src="https://raw.githubusercontent.com/BlaZe08-Dev/BlaZe08-Dev/main/assets/minicloud-architecture.svg" width="100%" alt="Animated MiniCloud architecture showing client submission, coordinator dispatch, worker execution and heartbeats, and PostgreSQL persistence" />

<sub>Moving packets illustrate job submission, worker dispatch, heartbeats, execution results and durable-state updates. This is the current v1.1.0 topology—not a future-state design.</sub>

</div>

**Engineering note:** MiniCloud v1.1.0 is a learning-oriented, pre-production system. It is not multi-tenant and its API/worker endpoints do not yet provide authentication, authorization or TLS. It must not be exposed to untrusted networks. AI-assisted dispatch and coordinator failover remain post-V1 design ideas, not implemented capabilities.

<div align="center">

[![Explore MiniCloud](https://img.shields.io/badge/EXPLORE%20REPOSITORY-ED3426?style=for-the-badge&logo=github&logoColor=black)](https://github.com/BlaZe08-Dev/MiniCloud)

</div>

## ⌘ 02 — PROJECT FIELDNOTES

A few builds worth exploring. The complete public repository inventory is generated below.

### ↳ INDEPENDENT BUILDS

<table>
<tr>
<td width="50%" valign="top">

<strong>01 / MINICLOUD</strong>

<sub>GO · DISTRIBUTED SYSTEMS · POSTGRESQL</sub>

<br/><img src="https://raw.githubusercontent.com/BlaZe08-Dev/BlaZe08-Dev/main/assets/project-animations/minicloud.svg" width="100%" height="76" alt="Animated MiniCloud job dispatch and worker execution" />

A distributed job-execution platform built around coordinator/worker orchestration, durable state, leases, retries and failure handling.

<a href="https://github.com/BlaZe08-Dev/MiniCloud">SOURCE ↗</a>

</td>
<td width="50%" valign="top">

<strong>02 / VISTA.JS</strong>

<sub>REACT 19 · RSC · FRAMEWORK ENGINEERING · RUST</sub>

A React framework with App Router conventions, Server Components, standalone output and a dual-engine architecture: webpack-backed default and Rust-backed Flashpack.

<a href="https://github.com/BlaZe08-Dev/vista">SOURCE ↗</a> · <a href="https://vista-js.vercel.app">WEBSITE ↗</a>

</td>
</tr>
<tr>
<td width="50%" valign="top">

<strong>03 / MIGRATIONX</strong>

<sub>RUST · POSTGRESQL · MIGRATION SAFETY</sub>

An early-stage migration-risk analysis system combining PostgreSQL AST inspection with disposable-database simulation and typed evidence contracts.

<a href="https://github.com/BlaZe08-Dev/MigrationX">SOURCE ↗</a>

</td>
<td width="50%" valign="top">

<strong>04 / CRIMEINTEL</strong>

<sub>FLUTTER · LOCAL AI · GRAPH ANALYSIS</sub>

A Linux desktop investigation workspace with a synthetic criminal dataset, retrieval-grounded assistant, derived relationship graph and tamper-evident audit log.

<a href="https://github.com/BlaZe08-Dev/Crime-Intel">SOURCE ↗</a>

</td>
</tr>
<tr>
<td width="50%" valign="top">

<strong>05 / FLAKEPRINT FRONTEND</strong>

<sub>FRONTEND · COMPANION REPOSITORY</sub>

A public companion repository associated with the Flakeprint tooling effort. Its README is not published yet, so implementation details are intentionally not inferred here.

<a href="https://github.com/BlaZe08-Dev/flakeprint-frontend">SOURCE ↗</a>

</td>
<td width="50%" valign="top">

<strong>06 / SMART EXPENSE ANALYZER</strong>

<sub>REACT · FASTAPI · PDF EXTRACTION · ML</sub>

Turns bank-statement PDFs into categorized transactions, editable spending categories and visual expense insights.

<a href="https://github.com/BlaZe08-Dev/Smart-AI-expense-Categorizer">SOURCE ↗</a>

</td>
</tr>
<tr>
<td width="50%" valign="top">

<strong>07 / HARMONIQ</strong>

<sub>FLASK · JAVASCRIPT · JAMENDO API</sub>

A music discovery and playback app with search, queues, playlists and a responsive listening interface.

<br/><img src="https://raw.githubusercontent.com/BlaZe08-Dev/BlaZe08-Dev/main/assets/project-animations/harmoniq.svg" width="100%" height="76" alt="Animated Harmoniq player with equalizer and playback timeline" />

<a href="https://github.com/BlaZe08-Dev/Harmoniq">SOURCE ↗</a> · <a href="https://harmoniq-yvun.onrender.com">LIVE DEMO ↗</a>

</td>
<td width="50%" valign="top">

<strong>08 / WEB EXPERIENCES</strong>

<sub>REACT · VITE · RESPONSIVE UI · VERCEL</sub>

Amara is a responsive lounge-and-café concept site; Salon Demo is a reusable, JSON-configured salon website template with WhatsApp enquiries.

<a href="https://github.com/BlaZe08-Dev/cafe-website">AMARA ↗</a> · <a href="https://github.com/BlaZe08-Dev/salon-demo">SALON TEMPLATE ↗</a>

</td>
</tr>
</table>

### ↳ COLLABORATIVE BUILDS

<sub>These repositories are owned by teammates. They are presented as collaborative work, not solo projects.</sub>

<table>
<tr>
<td width="50%" valign="top">

<strong>09 / FLAKEPRINT</strong>

<sub>GITHUB ACTIONS · TEST RELIABILITY · DEVELOPER TOOLING</sub>

Finds tests that fail and then pass on unchanged code, preserving run-linked evidence across CI attempts.

<a href="https://github.com/raunaksahahere/flakeprint">SOURCE ↗</a> · <a href="https://github.com/BlaZe08-Dev/flakeprint-frontend">FRONTEND REPOSITORY ↗</a>

</td>
<td width="50%" valign="top">

<strong>10 / KAVACH PAY</strong>

<sub>NEXT.JS · POSTGRESQL · FRAUD RISK</sub>

A simulated UPI-style payment app with a deterministic risk engine that explains suspicious payment and collect requests.

<br/><img src="https://raw.githubusercontent.com/BlaZe08-Dev/BlaZe08-Dev/main/assets/project-animations/kavach.svg" width="100%" height="76" alt="Animated Kavach Pay risk decision workflow" />

<a href="https://github.com/raunaksahahere/kavachPay">SOURCE ↗</a>

</td>
</tr>
<tr>
<td width="50%" valign="top">

<strong>11 / WEBTHREATDETECTION</strong>

<sub>CYBERSECURITY · REACT · PYTHON · WEB3</sub>

Investigates suspicious URLs, messages, emails and QR codes with evidence-grounded findings and an independently verifiable report registry.

<br/><img src="https://raw.githubusercontent.com/BlaZe08-Dev/BlaZe08-Dev/main/assets/project-animations/webthreat.svg" width="100%" height="76" alt="Animated WebThreatDetection evidence scanner" />

<a href="https://github.com/raunaksahahere/webThreatDetection">SOURCE ↗</a>

</td>
<td width="50%" valign="top">

<strong>12 / LOOPSATELLITE</strong>

<sub>EARTH OBSERVATION · TIME SERIES · GEOINT</sub>

Uses deterministic satellite-derived water measurements and seasonal anomaly detection to support evidence-backed wetland monitoring.

<br/><img src="https://raw.githubusercontent.com/BlaZe08-Dev/BlaZe08-Dev/main/assets/project-animations/loopsatellite.svg" width="100%" height="76" alt="Animated LoopSatellite wetland observation workflow" />

<a href="https://github.com/raunaksahahere/LoopSatellite">SOURCE ↗</a>

</td>
</tr>
</table>

## ◈ 02.5 — REPOSITORY INDEX

Automatically discovered repositories, grouped by ownership and ranked by total repository commits. Projects owned by my account are listed as independent work; repositories owned by others are listed as collaborative work.

<!-- AUTO-REPOSITORY-DIRECTORY:START -->
### Independent projects

| Repository | Description | Commits | Status |
|---|---|---:|---|
| [MiniCloud](https://github.com/BlaZe08-Dev/MiniCloud) | MiniCloud is a learning-oriented distributed job-execution platform written in Go (standard library plus pgx v5), with PostgreSQL 16 as the durable source of truth. A central coordinator accepts... | 791 | Active |
| [Vista.js](https://github.com/BlaZe08-Dev/vista) | Vista.js is a React 19 framework with App Router conventions, React Server Components, standalone .vista output, and a dual-engine model: | 121 | Active |
| [Flakeprint Frontend](https://github.com/BlaZe08-Dev/flakeprint-frontend) | React 19 + TypeScript frontend for Flakeprint, with a landing page, CI dashboard, project views and an interactive GitHub Actions quickstart. | 44 | Active |
| [CrimeIntel](https://github.com/BlaZe08-Dev/Crime-Intel) | AI-powered criminal-network analysis for a single investigator. A Flutter Linux desktop app with a synthetic criminal database, a retrieval-grounded chat assistant, an automatically derived... | 44 | Active |
| [Harmoniq](https://github.com/BlaZe08-Dev/Harmoniq) | Harmoniq is a modern, Spotify-inspired music streaming web app built with Flask and JavaScript. It provides a clean UI, smooth user experience, and dynamic music playback using the Jamendo API. | 42 | Active |
| [MigrationX](https://github.com/BlaZe08-Dev/MigrationX) | MigrationX is a Rust-based PostgreSQL migration risk analysis and simulation toolkit. Its goal is to inspect migration SQL, identify structural and locking hazards, exercise migrations in... | 17 | Active |
| [Smart Expense Analyzer](https://github.com/BlaZe08-Dev/Smart-AI-expense-Categorizer) | An AI-powered web app that analyzes bank statement PDFs and provides smart insights into spending habits. | 10 | Active |
| [flakeprint-demo-playwright](https://github.com/BlaZe08-Dev/flakeprint-demo-playwright) | Tiny Shop is a small web app (plain HTML/JS, no framework) with a fake JSON backend (server.js, Node, no dependencies) that answers with random latency. It has 14 Playwright browser tests... | 4 | Active |
| [flakeprint-demo-python](https://github.com/BlaZe08-Dev/flakeprint-demo-python) | A small billing module (billing/: invoices, tax, coupons, receipt e-mails, revenue reports) with 36 pytest tests. 31 of them are solid. 5 are flaky on purpose, each with one real-world cause, so... | 3 | Active |
| [flakeprint-demo-node](https://github.com/BlaZe08-Dev/flakeprint-demo-node) | A small orders/checkout API in Node.js + TypeScript, tested with Vitest, used to demo Flakeprint. Most tests are solid. Five are flaky on purpose, each for one common real-world reason, and one is... | 3 | Active |
| [Amara Café](https://github.com/BlaZe08-Dev/cafe-website) | A single-page, responsive website design for Amara, a lounge & café concept in Kolkata. | 3 | Active |
| [Salon Website Template](https://github.com/BlaZe08-Dev/salon-demo) | A ready-to-sell website for beauty parlours and salons. Everything about the salon is set in one file, salon.json. Change that file, push to GitHub, and Vercel, Netlify or Cloudflare Pages builds... | 3 | Active |

### Collaborative projects

| Repository | Description | Commits | Status |
|---|---|---:|---|
| [Flakeprint](https://github.com/raunaksahahere/flakeprint) | Flakeprint finds tests that fail and then pass on unchanged code. It runs as a GitHub Action after your tests, keeps its history on a flakeprint-data branch in your own repository, and links every... | 70 | Active |
| [Kavach Pay](https://github.com/raunaksahahere/kavachPay) | A simulated UPI-style payment app with a fraud shield that speaks up in the ten seconds before money leaves your account. | 40 | Active |
| [WebThreatDetection](https://github.com/raunaksahahere/webThreatDetection) | Paste a suspicious link, message, raw e-mail or QR code and get an evidence-based risk assessment. Every finding carries its source and its limitations. An AI explanation is grounded in those... | 35 | Active |
| [LoopSatellite](https://github.com/raunaksahahere/LoopSatellite) | A satellite-based monitoring tool that tells the difference between a wetland pond that shrank because it's April and one that shrank because someone filled it in — then builds an evidence-backed... | 32 | Active |
<!-- AUTO-REPOSITORY-DIRECTORY:END -->

## ⬡ 03 — THE ENGINEERING TOOLCHAIN

<div align="center">

<sub>TOOLS AND TECHNOLOGIES I'VE WORKED WITH THROUGH PROJECTS AND PRACTICE</sub>

<table>
<tr>
<td width="33%" align="center" valign="top">

<strong>01 / LANGUAGES</strong>

<sub>Core programming</sub>

<br/><br/>

<img src="https://skillicons.dev/icons?i=go,python,c,js,ts&theme=dark" alt="Go, Python, C, JavaScript and TypeScript" />

</td>
<td width="33%" align="center" valign="top">

<strong>02 / APPLICATIONS</strong>

<sub>Web and backend</sub>

<br/><br/>

<img src="https://skillicons.dev/icons?i=flask,nextjs,react,nodejs,tailwind&theme=dark" alt="Flask, Next.js, React, Node.js and Tailwind CSS" />

</td>
<td width="33%" align="center" valign="top">

<strong>03 / SYSTEMS & TOOLS</strong>

<sub>Data and workflow</sub>

<br/><br/>

<img src="https://skillicons.dev/icons?i=postgres,git,github,linux,docker,vscode&theme=dark" alt="PostgreSQL, Git, GitHub, Linux, Docker and VS Code" />

</td>
</tr>
</table>

<code>GO</code> <code>PYTHON</code> <code>FULL-STACK</code> <code>POSTGRESQL</code> <code>LINUX</code> <code>GIT</code>

</div>

## ▤ 04 — CONTRIBUTION TELEMETRY

<div align="center">

<img src="https://raw.githubusercontent.com/BlaZe08-Dev/BlaZe08-Dev/main/assets/commit-telemetry.svg" width="100%" alt="Animated all-time commit telemetry banner" />

<img width="49%" src="https://github-readme-stats.vercel.app/api/top-langs/?username=BlaZe08-Dev&layout=compact&hide_border=true&bg_color=10100f&title_color=8DA697&text_color=FAFAF9" alt="Most used languages" />

<br/>

<img width="70%" src="https://streak-stats.demolab.com?user=BlaZe08-Dev&theme=dark&hide_border=true&background=10100f&ring=8DA697&fire=ED3426&currStreakLabel=8DA697" alt="GitHub contribution streak" />

<br/><br/>

<strong>THE GITHUB KOI · A LIVING CONTRIBUTION SIGNAL</strong>

<sub>Daily activity shapes its growth, programming languages influence its colours, and sustained streaks unlock its full form. It rests during quiet periods and returns with your next contribution.</sub>

<br/>

<img src="koi/pond.gif" width="320" alt="Animated pixel-art koi swimming over a dark Japanese-inspired pond, generated nightly from public GitHub activity" />

<sub>Generated nightly by <a href="https://github.com/yalongwastaken/git-koi">GitKoi</a> · <a href="https://github.com/yalongwastaken/git-koi/blob/main/docs/getting-started.md">How it works</a></sub>

</div>

## ⌁ 05 — OPEN CHANNELS

<div align="center">

<a href="mailto:neeleshmalakar@gmail.com"><img src="https://img.shields.io/badge/EMAIL-8DA697?style=for-the-badge&logo=gmail&logoColor=black" alt="Email Neelesh" /></a>
<a href="https://www.linkedin.com/in/neeleshmalakar/"><img src="https://img.shields.io/badge/LINKEDIN-ED3426?style=for-the-badge&logo=linkedin&logoColor=black" alt="LinkedIn" /></a>
<a href="https://www.instagram.com/neels_archive/"><img src="https://img.shields.io/badge/INSTAGRAM-8DA697?style=for-the-badge&logo=instagram&logoColor=black" alt="Instagram" /></a>
<a href="https://medium.com/@Neelesh08"><img src="https://img.shields.io/badge/MEDIUM-ED3426?style=for-the-badge&logo=medium&logoColor=black" alt="Medium" /></a>
<a href="https://www.credly.com/users/neelesh-malakar"><img src="https://img.shields.io/badge/CREDLY-8DA697?style=for-the-badge&logo=credly&logoColor=black" alt="Credly" /></a>
<a href="https://github.com/BlaZe08-Dev"><img src="https://img.shields.io/badge/GITHUB-ED3426?style=for-the-badge&logo=github&logoColor=black" alt="GitHub" /></a>

<br/><br/>

```bash
$ echo "Keep building. Keep questioning. Keep engineering."
```

<strong><code>[ SYSTEM STATUS: ALWAYS BUILDING ]</code></strong>

<img src="https://capsule-render.vercel.app/api?type=waving&color=0:ED3426,50:4E4D44,100:070708&height=110&section=footer" width="100%" alt="" />

</div>

<!-- END PROFILE README -->
