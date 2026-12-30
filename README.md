# Vicson Yaris · Data Analyst Portfolio

Live site: https://spark-829.github.io/VicsonYaris_Portfolio

A single-page portfolio built with plain HTML, CSS and JavaScript (no build step), served by GitHub Pages.

The featured case study is the data pipeline (first section and the hero card). The Power BI case study is a four-page Power BI report on the [Olist Brazilian E-Commerce dataset](https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce): 99,441 orders placed between 2016 and 2018. The key visuals are rebuilt as interactive SVG charts in `script.js`, so they stay sharp and work in dark mode.

## The Power BI report

`VicsonYaris_Portfolio.pdf` is the full four-page report, exported from Power BI Desktop. Each report tab on the site shows the matching page as an image from `assets/dashboard/` (`overview.png`, `customers.png`, `delivery.png`, `products.png`). These images are rendered from the PDF.

When the report changes, export the PDF again and regenerate the four PNGs. Any slot whose image is missing stays hidden.

## The data pipeline case study

A summary of a daily ELT pipeline built for Nine Degrees North (NDN), a Baguio record label: it collects the label's public YouTube, TikTok and Instagram data (Python and Edge Functions, Supabase PostgreSQL, SQL staging and mart layers, Power BI and a first Tableau version). The figures in the Pipeline section of `index.html` (3,041 posts, 44 SQL scripts, 17 Edge Functions, 17 cron jobs, 242 DAX measures, 7 pages) come from the live (private) project. When it changes, update them there.

## The analytics engineering case study

A personal portfolio project: [retail-ops-analytics](https://github.com/spark-829/retail-ops-analytics). Real Online Retail II orders (UCI, CC BY 4.0) plus a synthetic ERP, loaded to BigQuery, modelled and tested in dbt, run daily by GitHub Actions, dbt docs at https://spark-829.github.io/retail-ops-analytics/. `assets/retail/dbt-lineage.jpg` is the full lineage graph from those docs (5 December 2026). The figures and findings in the `retail` section of `index.html` come from that repo's README and `docs/findings.md`. When it changes, update them here.

## The Excel case study

A sales and distribution workbook for a fictional FMCG distributor in North Luzon, built in Excel with formulas, PivotTables, slicers and VBA. The data is synthetic (generated with a Python script), and the site says so.

- `downloads/VicsonYaris_FMCG_Sales_Excel.xlsm`: the workbook visitors can download
- The tabs embed the live workbook from SharePoint (Excel for the web). The embedded file is a separate macro-free, view-only copy (`VicsonYaris_FMCG_Sales_Web.xlsx` in the Excel project folder): every sheet is protected except the filter dropdowns and slicers.
- The chart data in `script.js` (`XL`) and the figures in the Excel section of `index.html` come from the workbook. When the workbook changes, update both.

The workbook's source (generator, build script, VBA modules) lives outside this repo, in the Excel project folder.

## The records management system case study

A software project: a demo Records Management System built for Baguio City's Junior Software Developer job order (Next.js, Supabase, Cloudflare Workers). Live demo: https://baguio-rms.vicsonyaris29.workers.dev, code: https://github.com/spark-829/baguio-records-management-system. The six screenshots in `assets/rms/` are 1400 px JPEGs made from the live site on 30 November 2026. The figures in the Records section of `index.html` (8 modules, 8 security controls, 660+ tests, 45 migrations, 228 services, 9.7 s to 30 ms) come from that repo. When it changes, update them here.

## Other projects

The cards under "Other projects" cover smaller work: the [health IT helpdesk demo](https://github.com/spark-829/health-it-helpdesk) (live at https://spark-829.github.io/health-it-helpdesk/), the Be Better Wellness Center and Nine Degrees North client sites, the Pacificall work and the capstone.

## Project pages

Each case study also has its own page, so a different link can be sent for each kind of job:

- `records-system/`: https://spark-829.github.io/VicsonYaris_Portfolio/records-system/
- `power-bi/`: https://spark-829.github.io/VicsonYaris_Portfolio/power-bi/
- `excel/`: https://spark-829.github.io/VicsonYaris_Portfolio/excel/
- `data-pipeline/`: https://spark-829.github.io/VicsonYaris_Portfolio/data-pipeline/
- `analytics-engineering/`: https://spark-829.github.io/VicsonYaris_Portfolio/analytics-engineering/

These pages are built from `index.html` by `python3 tools/build_pages.py`. Edit `index.html`, then run the script and commit both. Page titles, descriptions and the contact text for each page are set at the top of the script.

## Link to a report tab

Every Power BI and Excel tab has its own link: the page address, then `#`, then the `id` of the tab's button in `index.html`. The link opens that tab and scrolls to its report. It works on the home page and on that report's own page:

- https://spark-829.github.io/VicsonYaris_Portfolio/power-bi/#tab-delivery
- https://spark-829.github.io/VicsonYaris_Portfolio/#tab-xteam

| Report | Tab links |
| --- | --- |
| Power BI | `#tab-overview`, `#tab-customers`, `#tab-delivery`, `#tab-products` |
| Excel | `#tab-xdash` (Dashboard), `#tab-xteam` (Sales team), `#tab-xmix` (Customers & products), `#tab-xauto` (Pivots & macros) |

To get a link, choose the tab on the site and copy the address from the browser.

## Files

- `index.html`: all page content
- `style.css`: layout and the light and dark themes
- `script.js`: chart data and rendering for both case studies, report tabs, theme toggle, mobile menu
