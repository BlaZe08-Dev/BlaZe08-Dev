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

<p>
  <a href="#-02--project-fieldnotes"><img src="https://img.shields.io/badge/VIEW%20PROJECTS-8DA697?style=for-the-badge" alt="View projects" /></a>
  <a href="#-05--open-channels"><img src="https://img.shields.io/badge/LET%27S%20CONNECT-ED3426?style=for-the-badge" alt="Let's connect" /></a>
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

Click any card to open its repository. [MiniCloud](#-01--the-core-system) has its own section above.

### ↳ INDEPENDENT BUILDS

<div align="center">

<a href="https://github.com/BlaZe08-Dev/vista"><img src="https://raw.githubusercontent.com/BlaZe08-Dev/BlaZe08-Dev/main/assets/projects/vista.svg" width="410" alt="Vista.js: A React framework with App Router conventions, Server Components and two build engines: webpack and the Rust-backed Flashpack." /></a>
<a href="https://github.com/BlaZe08-Dev/MigrationX"><img src="https://raw.githubusercontent.com/BlaZe08-Dev/BlaZe08-Dev/main/assets/projects/migrationx.svg" width="410" alt="MigrationX: Reads a PostgreSQL migration, then runs it in a disposable database to surface lock and rewrite risks before deploy. Early stage." /></a>
<a href="https://github.com/BlaZe08-Dev/Crime-Intel"><img src="https://raw.githubusercontent.com/BlaZe08-Dev/BlaZe08-Dev/main/assets/projects/crimeintel.svg" width="410" alt="CrimeIntel: A Linux desktop workspace for investigators: a derived relationship graph, a grounded assistant and a tamper-evident audit log. Synthetic data." /></a>
<a href="https://github.com/BlaZe08-Dev/Harmoniq"><img src="https://raw.githubusercontent.com/BlaZe08-Dev/BlaZe08-Dev/main/assets/projects/harmoniq.svg" width="410" alt="Harmoniq: A music streaming web app with search, a play queue, playlists and a fullscreen player that takes its colours from the artwork." /></a>

<sub>TRY THEM LIVE: <a href="https://vista-js.vercel.app">Vista.js website ↗</a> · <a href="https://harmoniq-yvun.onrender.com">Harmoniq demo ↗</a></sub>

</div>

### ↳ COLLABORATIVE BUILDS

<sub>Built with teammates. Most of these repositories live in a teammate's account.</sub>

<div align="center">

<a href="https://github.com/BlaZe08-Dev/Where-is-my-bus"><img src="https://raw.githubusercontent.com/BlaZe08-Dev/BlaZe08-Dev/main/assets/projects/bustruth.svg" width="410" alt="BusTruth: Audits a city's live bus feed, then gives riders a reliability score for every route and remembers their commute." /></a>
<a href="https://github.com/raunaksahahere/flakeprint"><img src="https://raw.githubusercontent.com/BlaZe08-Dev/BlaZe08-Dev/main/assets/projects/flakeprint.svg" width="410" alt="Flakeprint: Finds tests that fail and then pass on unchanged code, and links every finding to the exact CI runs behind it." /></a>
<a href="https://github.com/raunaksahahere/kavachPay"><img src="https://raw.githubusercontent.com/BlaZe08-Dev/BlaZe08-Dev/main/assets/projects/kavachpay.svg" width="410" alt="Kavach Pay: A simulated UPI app whose risk engine stops a suspicious payment and says why, in English, Hindi or Bengali." /></a>
<a href="https://github.com/raunaksahahere/webThreatDetection"><img src="https://raw.githubusercontent.com/BlaZe08-Dev/BlaZe08-Dev/main/assets/projects/webthreatdetection.svg" width="410" alt="WebThreatDetection: Paste a suspicious link, message, e-mail or QR code and get a risk report where every finding carries its source." /></a>
<a href="https://github.com/raunaksahahere/LoopSatellite"><img src="https://raw.githubusercontent.com/BlaZe08-Dev/BlaZe08-Dev/main/assets/projects/loopsatellite.svg" width="410" alt="LoopSatellite: Tells a pond that shrank because it is April from one that somebody filled in, across the East Kolkata Wetlands." /></a>
<a href="https://github.com/raunaksahahere/LoopSpill"><img src="https://raw.githubusercontent.com/BlaZe08-Dev/BlaZe08-Dev/main/assets/projects/loopspill.svg" width="410" alt="LoopSpill: Finds an oil slick in radar imagery, runs the sea backwards to where it started and ranks the ships that were there." /></a>

<sub>MORE: <a href="https://bustruth.onrender.com">BusTruth live app ↗</a> · <a href="https://github.com/BlaZe08-Dev/flakeprint-frontend">Flakeprint frontend ↗</a></sub>

</div>

### ↳ SMALLER BUILDS

| Project | What it does | Links |
|:---|:---|:---|
| **Smart Expense Analyzer** | Turns bank-statement PDFs into categorized transactions and spending charts. React and FastAPI. | [Source](https://github.com/BlaZe08-Dev/Smart-AI-expense-Categorizer) |
| **Amara** | A responsive lounge and café concept site for Kolkata. | [Source](https://github.com/BlaZe08-Dev/cafe-website) · [Live](https://cafe-website-rust-eight.vercel.app/) |
| **Salon Website Template** | A salon site set up from one JSON file, with bookings sent to WhatsApp. | [Source](https://github.com/BlaZe08-Dev/salon-demo) · [Live](https://salon-ebon-six.vercel.app) |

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

<img src="https://raw.githubusercontent.com/BlaZe08-Dev/BlaZe08-Dev/main/assets/contribution-graph.svg" width="100%" alt="Graph of my daily GitHub contributions over the last 30 days, with contribution and commit totals" />

<img src="https://raw.githubusercontent.com/BlaZe08-Dev/BlaZe08-Dev/main/assets/commit-telemetry.svg" width="100%" alt="Animated telemetry showing GitHub-counted all-time commit contributions, refreshed every six hours" />

<sub>Both are counted from GitHub's contribution data and refresh every six hours.</sub>

<img width="49%" src="https://github-readme-stats.vercel.app/api/top-langs/?username=BlaZe08-Dev&layout=compact&hide_border=true&bg_color=10100f&title_color=8DA697&text_color=FAFAF9" alt="Most used languages" />

<br/>

<img width="70%" src="https://streak-stats.demolab.com?user=BlaZe08-Dev&theme=dark&hide_border=true&background=10100f&ring=8DA697&fire=ED3426&currStreakLabel=8DA697" alt="GitHub contribution streak" />

</div>

### ↳ THE GITHUB KOI

<div align="center">

<img src="koi/pond.webp" width="100%" alt="Pixel-art koi swimming through a teal pond with lily pads, lotus flowers, reeds and stones, redrawn nightly from my public GitHub activity" />

<!-- koi-line:start -->
cruise today · 10-week streak · 2,688 contributions
<!-- koi-line:end -->

<sub>My activity sets its size, my languages set its colours, and a long streak unlocks its full form. Drawn nightly by <a href="https://github.com/yalongwastaken/git-koi">GitKoi</a>.</sub>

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
