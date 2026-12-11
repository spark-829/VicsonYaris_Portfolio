"""Build one page per project from index.html.

index.html stays the single source. Each project section is copied into
<slug>/index.html with its own title, header, contact block and footer, so a
different link can be sent for each kind of job.

Run after editing index.html:  python3 tools/build_pages.py
"""
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SRC = (ROOT / "index.html").read_text(encoding="utf-8")

# slug, nav label, section id, page title, meta description, contact heading, contact text, footer note
PAGES = [
    ("data-pipeline", "Data pipeline", "pipeline",
     "Data pipeline case study: social media ELT · Vicson Yaris",
     "A daily social media ELT pipeline by Vicson Yaris: Python and Edge Functions, Supabase PostgreSQL, SQL models and Power BI.",
     "Open to data analyst and data engineering roles",
     "I'm looking for entry-level data analyst, BI and data engineering roles. The quickest way to reach me is email.",
     "The pipeline case study uses public data and labels its synthetic test data."),
    ("analytics-engineering", "dbt + BigQuery", "retail",
     "Analytics engineering case study: dbt and BigQuery retail warehouse · Vicson Yaris",
     "A personal portfolio project by Vicson Yaris: real Online Retail II orders and a labelled synthetic ERP, loaded to BigQuery, modelled and tested in dbt, scheduled daily in GitHub Actions, with an RFM and churn notebook.",
     "Open to analytics engineering and data roles",
     "I'm looking for entry-level analytics engineering, data analyst and BI roles. The quickest way to reach me is email.",
     'Order data: <a href="https://archive.ics.uci.edu/dataset/502/online+retail+ii" target="_blank" rel="noopener">Online Retail II (UCI, CC BY 4.0)</a>. The ERP data in this project is synthetic.'),
    ("power-bi", "Power BI", "case-study",
     "Power BI case study: Olist e-commerce · Vicson Yaris",
     "A four-page Power BI analysis of 99,441 Olist e-commerce orders by Vicson Yaris: retention, delivery, products and sellers, with interactive charts.",
     "Open to data analyst roles",
     "I'm looking for entry-level data analyst and BI roles, and I'm open to analytics and automation collaborations. The quickest way to reach me is email.",
     'Case study data: <a href="https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce" target="_blank" rel="noopener">Olist public dataset (Kaggle)</a>. The charts on this page were rebuilt from the Power BI report.'),
    ("excel", "Excel", "excel",
     "Excel case study: FMCG sales workbook · Vicson Yaris",
     "An Excel sales and distribution workbook by Vicson Yaris: formulas, PivotTables, slicers and VBA, with a live view of the workbook.",
     "Open to data analyst roles",
     "I'm looking for entry-level data analyst and BI roles, and I'm open to analytics and automation collaborations. The quickest way to reach me is email.",
     "The Excel case study uses synthetic data."),
    ("records-system", "Records system", "rms",
     "Records Management System for Baguio City · Vicson Yaris",
     "A working demo of a records management system for Baguio City Hall by Vicson Yaris: all eight job-order modules, access rules in the database, Next.js, Supabase and Cloudflare Workers.",
     "Open to junior software developer roles",
     "I'm looking for junior developer roles, especially systems that help a public office serve people faster. The quickest way to reach me is email.",
     "The records, names and accounts in the demo are made up. It is not an official City system."),
]


SITE = "https://spark-829.github.io/VicsonYaris_Portfolio/"
# Link preview image for each page (shown when the link is shared on LinkedIn, Slack, etc.)
PREVIEW = {
    "data-pipeline": "assets/previews/data-pipeline.png",
    "analytics-engineering": "assets/retail/dbt-lineage.jpg",
    "power-bi": "assets/previews/power-bi.png",
    "excel": "assets/previews/excel.png",
    "records-system": "assets/previews/records-system.png",
}


def section(sid):
    m = re.search(r'\n    <section class="[^"]*" id="%s".*?\n    </section>\n' % re.escape(sid), SRC, re.S)
    assert m, sid
    return m.group(0)


head_m = re.search(r"<head>.*?</head>", SRC, re.S)
contact = section("contact")


def fix_paths(html):
    # Pages live one folder down, so local files need ../
    return re.sub(r'(href|src)="(?!https?:|mailto:|#|\.\./)([^"]+)"', r'\1="../\2"', html)


for slug, label, sid, title, desc, c_head, c_text, foot in PAGES:
    head = head_m.group(0)
    head = re.sub(r"<title>.*?</title>", f"<title>{title}</title>", head)
    head = re.sub(r'<meta name="description" content="[^"]*">', f'<meta name="description" content="{desc}">', head)
    head = re.sub(r'<meta property="og:title" content="[^"]*">', f'<meta property="og:title" content="{title}">', head)
    head = re.sub(r'<meta property="og:description" content="[^"]*">', f'<meta property="og:description" content="{desc}">', head)
    head = re.sub(r'<meta property="og:url" content="[^"]*">', f'<meta property="og:url" content="{SITE}{slug}/">', head)
    head = re.sub(r'<meta property="og:image" content="[^"]*">', f'<meta property="og:image" content="{SITE}{PREVIEW.get(slug, PREVIEW["data-pipeline"])}">', head)
    nav = ['          <li><a href="../">All projects</a></li>']
    for s2, l2, *_ in PAGES:
        cur = ' aria-current="page"' if s2 == slug else ""
        nav.append(f'          <li><a href="../{s2}/"{cur}>{l2}</a></li>')
    nav.append('          <li><a href="#contact">Contact</a></li>')
    topbar = re.search(r'  <header class="topbar">.*?</header>', SRC, re.S).group(0)
    topbar = re.sub(r'<ul class="nav-links" id="nav-links">.*?</ul>',
                    '<ul class="nav-links" id="nav-links">\n' + "\n".join(nav) + "\n        </ul>", topbar, flags=re.S)
    topbar = topbar.replace('href="#top"', 'href="../"')
    c = contact.replace('Open to data analyst roles', c_head)
    c = re.sub(r"(<h2 id=\"contact-title\">.*?</h2>\n\s*<p>).*?(</p>)", lambda m: m.group(1) + c_text + m.group(2), c, flags=re.S)
    byline = ('    <div class="wrap byline"><p>A project by <strong>Vicson Yaris</strong>, Computer Engineering graduate, '
              'Baguio City · <a href="../">See all my projects</a></p></div>\n')
    page = (
        "<!DOCTYPE html>\n<!-- Built by tools/build_pages.py from index.html. Edit index.html, then run the script. -->\n"
        '<html lang="en">\n' + head + "\n<body>\n"
        '  <a class="skip" href="#main">Skip to content</a>\n\n' + topbar + "\n\n"
        '  <main id="main" class="project-page">\n' + byline + section(sid) + c + "  </main>\n\n"
        '  <footer class="footer">\n    <div class="wrap">\n      <p>© <span id="year">2026</span> Vicson Yaris. ' + foot + "</p>\n    </div>\n  </footer>\n\n"
        '  <div class="tooltip" id="tooltip" role="status" aria-live="polite" hidden></div>\n'
        '  <script src="script.js"></script>\n</body>\n</html>\n'
    )
    # "Featured" only makes sense on the home page
    page = page.replace("Featured case study · Data engineering", "Data engineering case study")
    out = ROOT / slug / "index.html"
    out.parent.mkdir(exist_ok=True)
    out.write_text(fix_paths(page), encoding="utf-8")
    print("wrote", out.relative_to(ROOT))
