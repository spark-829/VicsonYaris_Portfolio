# Vicson Yaris · Data Analyst Portfolio

**Live site: [spark-829.github.io/VicsonYaris_Portfolio](https://spark-829.github.io/VicsonYaris_Portfolio/)**

I'm a data analyst and Computer Engineering graduate in Baguio City, Philippines. I work in Power BI, DAX, Excel, SQL (PostgreSQL, BigQuery), dbt and Python, and I like building the whole path from raw data to the report someone actually reads.

This repo is the source of my portfolio site. Each project below has its own page, so you can open the one that matches the role.

[![Data pipeline case study page](assets/previews/data-pipeline.png)](https://spark-829.github.io/VicsonYaris_Portfolio/data-pipeline/)

## Projects

| Project | What it is | Tools |
|---|---|---|
| [Social media data pipeline](https://spark-829.github.io/VicsonYaris_Portfolio/data-pipeline/) | A daily ELT pipeline for a Philippine record label's public YouTube, TikTok and Instagram data. It has run every day since October 2026: 3,041 posts tracked, 44 SQL scripts, 17 scheduled jobs and a 7-page Power BI report. The code stays private, and the case study uses public data only. | Python, TypeScript Edge Functions, Supabase PostgreSQL, SQL, pg_cron, Power BI |
| [Retail warehouse in dbt and BigQuery](https://spark-829.github.io/VicsonYaris_Portfolio/analytics-engineering/) | Two years of real online-retail orders plus a synthetic ERP, loaded to BigQuery, modelled and tested in dbt, and rebuilt daily by GitHub Actions. Includes an RFM and churn notebook. [Code](https://github.com/spark-829/retail-ops-analytics) · [dbt docs](https://spark-829.github.io/retail-ops-analytics/) | BigQuery, dbt, Python, GitHub Actions, Power BI |
| [Olist e-commerce report](https://spark-829.github.io/VicsonYaris_Portfolio/power-bi/) | A four-page Power BI report on 99,441 orders that asks why a growing marketplace stopped growing in 2018, and ranks what to fix first. [Full report (PDF)](VicsonYaris_Portfolio.pdf) | Power BI, Power Query, DAX |
| [FMCG sales workbook](https://spark-829.github.io/VicsonYaris_Portfolio/excel/) | A sales and distribution workbook for a fictional distributor in Baguio (30,021 synthetic order lines). Slicers drive every KPI, chart and top-5 list. You can try it live in the browser or [download the .xlsm](downloads/VicsonYaris_FMCG_Sales_Excel.xlsm). | Excel, PivotTables, VBA, Python |
| [Records management system](https://spark-829.github.io/VicsonYaris_Portfolio/records-system/) | A working demo of the records system in Baguio City's Junior Software Developer job order: registration, routing, search, audit log and access rules enforced in the database. [Live demo](https://baguio-rms.vicsonyaris29.workers.dev) · [Code](https://github.com/spark-829/baguio-records-management-system) | Next.js, TypeScript, Supabase, Cloudflare Workers |

The site also lists two client websites and my HR reporting work at Pacificall Inc.

## About the site

Plain HTML, CSS and JavaScript, hosted on GitHub Pages. The charts are hand-written SVG in `script.js`, so they stay sharp and work in dark mode. `index.html` is the single source; `tools/build_pages.py` copies each case study into its own page.

How to update the figures, screenshots and project pages is in [docs/MAINTAINING.md](docs/MAINTAINING.md).

## Contact

I'm open to entry-level data analyst, BI and analytics engineering roles.

[LinkedIn](https://www.linkedin.com/in/vicson-yaris-67a1b9160) · vicsonyaris29@gmail.com
