# Tech Used: Vicson Yaris

Built 3 December 2026 from every GitHub repo under `spark-829` (16 repos, read at their latest commit), the portfolio site, the CV generator's skills library (`generator/build.py`) and `my-details.md`. Use this as the source of truth before writing "I haven't used X" in a CV or cover letter.

**How to read the labels**

- **Repo**: seen in code, config or a dependency file in that repo.
- **Docs**: written in the repo's README, CLAUDE.md or docs, not seen in code.
- **Template**: came with a starter template or fork; Vic may not have worked with it directly.
- **CV only**: on the CV or `my-details.md` with no repo evidence (usually work or training: Pacificall internship, Northridge Data Analytics Level III). Still true, just not provable from GitHub.

**Repos and what they are**

| Repo | What it is |
|---|---|
| baguio-records-management-system (public) | Records Management System demo, live at baguio-rms.vicsonyaris29.workers.dev |
| ndn-social-pipeline (private) | Social media ELT pipeline for a record label, Power BI report |
| REALS.PH_PIPELINE (private) | Second ELT pipeline (real estate company) plus a Next.js web app |
| NDN_Website (private) | Record label website, hosted on Vercel |
| bebetterwellcenter_website (private) | Wellness center site with booking requests, Cloudflare |
| VicsonYaris_Portfolio (public) | Portfolio site on GitHub Pages: Power BI, Excel, pipeline and RMS case studies |
| retail-ops-analytics (public, 5 Dec 2026) | Analytics engineering portfolio project: real UCI Online Retail II orders plus synthetic ERP data, loaded to BigQuery, modelled and tested with dbt, scheduled in GitHub Actions |
| health-it-helpdesk (public, Dec 2026) | Health IT support desk demo with fictional data, live at spark-829.github.io/health-it-helpdesk |
| beezaide (private) | beezaide.com site built from a Next.js template |
| MTY-Biogas (private, Nov 2025) | Django biogas monitoring dashboard with Firebase, from an AppSeed Argon template |
| Esp32_Code, Testessss (private) | ESP32 MicroPython firmware: Wi-Fi setup portal, sensor reads, Firebase |
| login_system_bsu (private) | Arduino C++ logging device |
| spark-829 (public) | GitHub profile README |
| Web-Scraper---Spark | Empty repo |
| next-js-docker, Django-tailwind-sample, DashboardDemo | Forks, not Vic's own work |

---

## Languages

| Tech | Evidence |
|---|---|
| TypeScript | Repo: baguio-records-management-system (315 .ts/.tsx files), NDN_Website, bebetterwellcenter_website, REALS.PH_PIPELINE/web, beezaide; Supabase Edge Functions in ndn-social-pipeline |
| JavaScript | Repo: portfolio `script.js` (SVG charts), Node scripts (`.mjs`) in RMS, BBWC, NDN site |
| Python | Repo: ndn-social-pipeline (8 extractors, Power BI build/audit tools), REALS.PH_PIPELINE (`reals_pipeline` package, pytest), RMS seed generators, portfolio `tools/build_pages.py`, MTY-Biogas (Django), retail-ops-analytics (loader, synthetic data generator, churn model) |
| MicroPython | Repo: Esp32_Code, Testessss (`machine`, `network`, `urequests`) |
| SQL (PostgreSQL) | Repo: RMS (45+ migrations), ndn-social-pipeline (44 SQL scripts: raw, staging, mart), REALS.PH_PIPELINE (`sql/`, migrations), NDN_Website, BBWC (`db/`) |
| C++ (Arduino) | Repo: login_system_bsu (SD, TMRpcm, RTClib, Adafruit SSD1306) |
| HTML, CSS | Repo: portfolio (plain HTML/CSS/JS), Django templates in MTY-Biogas |
| Bash | Repo: RMS `scripts/backup/*.sh` (backup, restore drill, audit check) |
| DAX | Repo: ndn-social-pipeline Power BI model (`_Measures.tmdl`, 242 measures per README). CV: Pacificall internship |
| VBA | Repo: portfolio `downloads/VicsonYaris_FMCG_Sales_Excel.xlsm`. CV: Northridge training |
| Google Apps Script | Repo: ndn-social-pipeline `google_sheets/ndn_feed.gs` |
| Deno (runtime) | Docs/Repo: ndn-social-pipeline Edge Functions and their tests |
| PHP, Java | CV only |

## Frameworks and libraries

| Tech | Evidence |
|---|---|
| Next.js (App Router; v15 and v16) | Repo: RMS, NDN_Website, BBWC, REALS.PH_PIPELINE/web, beezaide |
| React | Repo: same as Next.js |
| Tailwind CSS (v4) | Repo: RMS, NDN_Website, BBWC, REALS.PH_PIPELINE/web, beezaide; MTY-Biogas (Tailwind build) |
| shadcn/ui, Base UI, lucide-react, class-variance-authority | Repo: NDN_Website, BBWC, REALS.PH_PIPELINE/web |
| Zod (validation) | Repo: RMS (`zod` dependency, used in `records/new/actions.ts`) |
| Vite, React 19, React Router (hash router) | Repo: health-it-helpdesk (single-page app on GitHub Pages, Supabase with RLS, Tailwind 4) |
| pdf-lib, pdfjs-dist, qrcode, postal-mime | Repo: RMS (PDF handling, QR routing slips, email parsing) |
| Django | Repo: MTY-Biogas (views, forms, Firebase auth; Template base). Forks: Django-tailwind-sample, DashboardDemo |
| gunicorn, whitenoise | Repo: MTY-Biogas (Template) |
| requests, BeautifulSoup, psycopg, python-dotenv | Repo: REALS.PH_PIPELINE, ndn-social-pipeline |
| yt-dlp | Repo: ndn-social-pipeline, REALS.PH_PIPELINE (TikTok and YouTube extraction) |
| Playwright (Python, Chromium) | Repo: ndn-social-pipeline (`extract_spotify.py`, `extract_tiktok_extras.py`, `extract_benchmarks_tiktok.py`, run in GitHub Actions). Used for scraping, not E2E testing |
| Puppeteer (puppeteer-core) | Repo: dev dependency in NDN_Website, BBWC, REALS.PH_PIPELINE/web (audit scripts) |
| next-auth, axios, AOS, react-slick | Template: beezaide (came with the Venus Next.js template) |

## Databases and backend services

| Tech | Evidence |
|---|---|
| PostgreSQL | Repo: RMS, ndn-social-pipeline, REALS.PH_PIPELINE, NDN_Website, BBWC |
| Supabase (Postgres, Auth, Storage) | Repo: RMS (`@supabase/ssr`, Auth, private Storage bucket), BBWC, REALS.PH_PIPELINE/web (Auth sign-up), NDN_Website, ndn-social-pipeline |
| Row-level security, triggers, functions, migrations | Repo: RMS migrations (RLS on every table, hash-chained audit triggers) |
| Supabase Edge Functions | Repo: ndn-social-pipeline (17 functions per README) |
| pg_cron | Repo: ndn-social-pipeline (17 cron jobs), RMS |
| Firebase (Realtime Database, Auth, firebase_admin) | Repo: MTY-Biogas, Esp32_Code |
| SQLite | Template/Fork: MTY-Biogas, Django-tailwind-sample |
| Google BigQuery | Repo: retail-ops-analytics (raw, staging, marts, ml datasets; loaded with google-cloud-bigquery; daily run green from 5 Dec 2026). Runs on the free BigQuery sandbox, so MERGE/DELETE (incremental merges, snapshots) run on DuckDB in CI, not on BigQuery |
| Microsoft Access | Vic's word (2026-12-18): about 2 years of database management at Mountain Lodge Hotel and Restaurant (IT Administrator, 2021-2024). No files or repo |
| DuckDB | Repo: retail-ops-analytics (local and CI warehouse; dbt-duckdb) |

## Hosting, deploy and DevOps

| Tech | Evidence |
|---|---|
| **Vercel** | Docs: REALS.PH_PIPELINE `CLAUDE.md` lines 32-35: NDN_Website is the Vercel project `ndn-website` (ndn-website-seven.vercel.app, live at ninedegreesnorth.beezaide.com); beezaide.com's tracker site (Next.js, Supabase login) runs on Vercel. Repo: REALS.PH_PIPELINE `vercel.json` (Vercel services config for the web app, planned at realsph.beezaide.com) |
| Cloudflare Workers (via OpenNext), Wrangler | Repo: RMS (`@opennextjs/cloudflare`, deploy script; live on workers.dev), BBWC (`wrangler.jsonc`, deploy workflow) |
| Cloudflare R2 | Docs: RMS README (nightly encrypted backups) |
| Cloudflare DNS | Docs: BBWC `PRODUCT.md` (hosting and DNS on Cloudflare) |
| GitHub Pages | Repo/Docs: VicsonYaris_Portfolio (live at spark-829.github.io/VicsonYaris_Portfolio) |
| Squarespace DNS | Docs: REALS.PH_PIPELINE `CLAUDE.md` (beezaide.com CNAMEs) |
| Render | Template: MTY-Biogas `render.yaml` (not confirmed deployed) |
| Docker, docker-compose | **Used (Vic confirmed, 3 Dec 2026).** Repo: MTY-Biogas Dockerfile and docker-compose.yml (from the AppSeed template), nginx config. Fork: next-js-docker |
| GitHub Actions | Repo: RMS (CI, backups, restore drill, uptime, audit check), ndn-social-pipeline (5 scheduled workflows), REALS.PH_PIPELINE (daily, weekly, tests, security), NDN_Website, BBWC (deploy) |
| GitHub Actions scheduled data pipeline (cron), GitHub Pages deploy from Actions | Repo: retail-ops-analytics (`daily.yml`: load, dbt build, scoring, dbt docs to Pages; `ci.yml`) |
| Google Cloud (gcloud, IAM service accounts, Workload Identity Federation) | Repo: retail-ops-analytics (`infra/gcp-setup.sh`; GitHub Actions logs in to BigQuery with no key file) |
| CodeQL, gitleaks, OSV-Scanner, dependency review, secretlint, lockfile-lint, eslint-plugin-security, npm audit | Repo: RMS, NDN_Website, REALS.PH_PIPELINE, BBWC workflows and scripts |
| Supabase CLI | Repo: RMS backup and restore-drill workflows |
| Git, GitHub | Repo: all |

## Testing and quality

| Tech | Evidence |
|---|---|
| Vitest | Repo: RMS (`npm test`, 660+ tests per portfolio), health-it-helpdesk (45 tests) |
| pytest | Repo: REALS.PH_PIPELINE, retail-ops-analytics (loader and generator tests) |
| dbt tests (generic, singular, custom generic tests), sqlfluff | Repo: retail-ops-analytics (112 dbt tests, sqlfluff lint in CI) |
| Python unit tests, Deno tests | Repo/Docs: ndn-social-pipeline (`test_extract_*.py`, Edge Function helper tests) |
| axe-core (accessibility) | Repo: RMS, NDN_Website, BBWC, REALS.PH_PIPELINE/web |
| ESLint, `tsc --noEmit` | Repo: RMS, NDN_Website, BBWC, REALS.PH_PIPELINE/web |
| Penetration testing | Repo: RMS migration `rms_pentest_fixes.sql` |

## AI and automation

| Tech | Evidence |
|---|---|
| DeepSeek API (LLM) | Repo: RMS (server-only `fetch` to api.deepseek.com: scan-to-prefill, search, summaries, chat, with spending cap) |
| Claude Code (incl. subagents), Cursor | Repo: `.claude/` agents and skills in RMS, BBWC, REALS.PH_PIPELINE. CV: daily use (Vic confirmed) |
| Telegram Bot API | Repo: BBWC (`lib/booking-telegram.ts`, booking alerts) |
| Resend, FormSubmit (email) | Repo: BBWC (`api.resend.com`, formsubmit.co fallback). Docs: REALS.PH_PIPELINE `.env.example` |
| Power Automate, Power Apps, SharePoint | CV only (Pacificall internship). Portfolio embeds an Excel workbook from SharePoint |
| n8n (self-hosted) | Vic confirmed 2026-12-04: self-hosted n8n workflows in a personal project. No repo evidence; Vic didn't say what the workflows did, so keep claims general |
| Make, Zapier | No evidence |

## Data, BI and APIs

| Tech | Evidence |
|---|---|
| Power BI (PBIP, TMDL model, PBIR report) | Repo: ndn-social-pipeline `powerbi/` (7 pages). Portfolio: 4-page Olist report PDF. CV: Pacificall |
| Power Query | CV only (Pacificall, Northridge) |
| Tableau | Repo: ndn-social-pipeline (`build_tableau_workbook.py`, `export_tableau.py`, first dashboard version) |
| Excel (PivotTables, slicers, XLOOKUP, VBA) | Repo: portfolio `.xlsm` workbook. CV: Pacificall, hotel IT job |
| Looker Studio | CV only (on profile README toolkit, no project) |
| pandas | Repo: retail-ops-analytics (`ingest/`, `analysis/`). Earlier: docs only (Excel case study script outside the repo) |
| dbt Core (models, sources, tests, snapshots SCD2, incremental models, macros, exposures, docs) | Repo: retail-ops-analytics (`dbt/`; dbt-bigquery and dbt-duckdb adapters) |
| scikit-learn (logistic regression, gradient boosting, time-split validation, ROC-AUC, Brier) | Repo: retail-ops-analytics (`analysis/churn.py`) |
| Jupyter (nbconvert), matplotlib | Repo: retail-ops-analytics (`analysis/customer_rfm_churn.ipynb`, executed in CI) |
| RFM segmentation, churn modelling, cohort retention | Repo: retail-ops-analytics |
| Inventory, purchasing and freight data (days of cover, reorder point, supplier on-time/fill rate, freight billing validation) | Repo: retail-ops-analytics, on **synthetic** ERP data |
| ELT modelling (raw, staging, mart layers) | Repo: ndn-social-pipeline, REALS.PH_PIPELINE |
| YouTube Data API v3, YouTube Analytics API (OAuth) | Repo: ndn-social-pipeline, REALS.PH_PIPELINE |
| Instagram Graph API (Business Discovery) | Repo: ndn-social-pipeline, REALS.PH_PIPELINE |
| TikTok Business API | Repo: ndn-social-pipeline (`027_tiktok_business_api.sql`, STEP6B doc) |
| Spotify, Deezer, kworb | Repo: ndn-social-pipeline |
| Google Calendar API | Repo: NDN_Website (calendar page) |
| Google Analytics 4 | Repo: BBWC (ID set, loads only after the visitor accepts cookies) |
| Cloudflare Web Analytics | Repo: BBWC (`src/app/layout.tsx`, live from Dec 2026) |
| Plausible | Docs mention only (NDN_Website, BBWC, REALS) |
| OAuth 2.0 | Repo: ndn-social-pipeline (YouTube Analytics consent flow) |

## Security

| Tech | Evidence |
|---|---|
| RBAC, RLS, audit logging, TOTP two-step sign-in, account lockout | Repo: RMS |
| CSP and security headers | Repo: RMS, BBWC (`check-security.mjs`) |
| Data Privacy Act (RA 10173) | Repo: RMS privacy notice and access reports |

## Hardware and IoT

| Tech | Evidence |
|---|---|
| ESP32 (MicroPython, Wi-Fi captive portal, ADC sensors) | Repo: Esp32_Code, Testessss |
| Arduino (SD card, RTC, OLED, audio) | Repo: login_system_bsu |

---

## Claims to fix (fixed 2026-12-03 for the 7 letters marked FIXED)

Cover letters that say Vic lacks a tech the repos show Vic has used. File names are inside `Tailored CVs\`.

| File | Says | What the evidence shows |
|---|---|---|
| OnlineJobs - AI Automation Engineer (Bodyfit) / Cover Letter | "I haven't used n8n or deployed on Vercel yet" | **Wrong on Vercel.** NDN_Website and the beezaide.com tracker run on Vercel. The n8n part was correct then; Vic confirmed self-hosted n8n on 2026-12-04 | **FIXED 2026-12-03.** (Bodyfit role is Done/applied, letter not changed)
| Idea Venture Studio - Web Developer / Cover Letter | "I deploy to Cloudflare Workers rather than Vercel" | **Misleading.** Vic deploys to both; say Vercel and Cloudflare Workers | **FIXED 2026-12-03.**
| OnlineJobs - Full-Stack TypeScript Developer (Next.js, PostgreSQL, AI-Assisted) / Cover Letter | "I haven't used ... Tailwind on a real project yet (I used Supabase Auth and plain CSS)" | **Wrong on Tailwind.** Tailwind is in RMS, NDN_Website, BBWC, REALS web and beezaide. Prisma: correct. NextAuth: only in the beezaide template, so "haven't" is fair | **FIXED 2026-12-03.**
| Optimum Source - Front End Developer / Cover Letter (PDF and loose .txt) | "I haven't used React Hook Form, Zod or TanStack Query" | **Wrong on Zod.** RMS uses Zod for form validation. The other two are correct | **FIXED 2026-12-03.**
| OnlineJobs - Full-Stack Developer (Next.js, Python & AI SaaS) / Cover Letter | "I haven't used FastAPI, Docker or Playwright in a real project yet" | **Wrong on Docker** (Vic has run things in Docker) **and Playwright** (ndn-social-pipeline scrapers). FastAPI: correct | **FIXED 2026-12-03.**
| OnlineJobs - Full-Stack Software Engineer, Maintenance QA & Tech Ops (Lumina) / Cover Letter | "I haven't used Playwright or Cypress yet" | **Partly wrong.** Vic has used Playwright for scraping, not for E2E tests. Reword to "not for E2E testing" | **FIXED 2026-12-03.**
| Blue Brick - Software Engineer / Cover Letter (PDF and .txt) | "I haven't used Docker or AWS at work yet" | **Undersells Docker.** Vic has used Docker (MTY-Biogas); "at work" is technically true. Better: "I've used Docker on projects but not AWS" | **FIXED 2026-12-03.**
| OnlineJobs - AI Data Analyst (Bodyfit) / Cover Letter | "my Python work is pipelines and scripts, not pandas analysis" | Consistent with the repos (no pandas imports), but the profile README lists pandas. Make the two agree |
| Coalition Technologies - Remote Reporting Analyst / Cover Letter | "I haven't used Google Analytics ... in a client setting" | Fair: GA4 is wired into the BBWC client site but switched off. Could say "set up GA4 on a client site" |

Claims checked and correct (no repo evidence): Snowflake, Databricks, Fivetran, ThoughtSpot, Metabase, R, Airflow, Prefect, MongoDB, NestJS, Prisma, Jest, Cypress, AWS, Make, Neon, Pipedrive, Salesforce, QuickBooks, SPSS, Qualtrics, Alchemer, SQL Server, EDI/X12, FFmpeg. (n8n removed 2026-12-04: Vic confirmed self-hosted use; dbt and BigQuery removed 2026-12-05: now in retail-ops-analytics. Airflow and Prefect are still not used: the project schedules with GitHub Actions)

## Worth adding to the CV skills library

These have repo evidence but are missing from `generator/build.py` `SK`: Vercel, Tailwind CSS, shadcn/ui, Zod, Playwright (scraping), yt-dlp, BeautifulSoup, Docker, Google Apps Script, Telegram Bot API, Resend, Cloudflare R2, DeepSeek API, YouTube/Instagram Graph APIs, ESP32/MicroPython, Arduino.

## Side note

The Firebase service-account key committed in MTY-Biogas (`secret.json`) is removed in PR https://github.com/spark-829/MTY-Biogas/pull/1 (Firebase project paused). The key is still in that repo's git history. `Testessss/wifiCred.py` still holds a Wi-Fi password.
