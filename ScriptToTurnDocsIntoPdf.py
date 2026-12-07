"""
HOW TO USE 
In your terminal install these packages
`pip install playwright beautifulsoup4 pypdf`
`playwright install chromium`

After, make sure the web documentation is AVAILABLE at `http://localhost:8000/`
meaning that you are local hosting the html pages.

Then run this script by doing `python ScriptToTurnDocsIntoPdf.py`
and it will create in the same file a 'docs.pdf' and a ton of 'page_#.pdf'
all will be in the `docs.pdf`
"""

import re
from urllib.parse import urljoin, urldefrag
from playwright.sync_api import sync_playwright
from pypdf import PdfWriter

START = "http://localhost:8000/"
seen, queue, files = set(), [START], []

with sync_playwright() as p:
    browser = p.chromium.launch()
    page = browser.new_page()
    while queue:
        url = queue.pop(0)
        if url in seen:
            continue
        seen.add(url)
        page.goto(url, wait_until="networkidle")
        name = f"page_{len(files):03d}.pdf"
        page.pdf(path=name, format="A4", print_background=True)
        files.append(name)
        for href in page.eval_on_selector_all("a[href]", "els => els.map(e => e.href)"):
            href = urldefrag(href)[0]
            if href.startswith(START) and href.endswith((".html", "/")) and href not in seen:
                queue.append(href)
    browser.close()

merger = PdfWriter()
for f in files:
    merger.append(f)
merger.write("docs.pdf")
