"""Build the arXiv PDF of the preprint from reports/Venus clouds preprint.md.

Usage: python3 -I reports/arxiv/build_pdf.py --author "Name" --affiliation "Affiliation" --email "contact" [--out PATH]
The author line is filled in the Markdown; the arguments only apply while it still holds the placeholder. Needs pandoc and Playwright with Chromium.
Steps: fill the author line, pandoc Markdown to a self-contained HTML file (figures embedded), Chromium prints it
to a Letter-size PDF with page numbers. arXiv accepts PDF files that were not made from TeX.
"""
import argparse, os, subprocess, sys, tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
REPORTS = os.path.dirname(HERE)
SRC = os.path.join(REPORTS, 'Venus clouds preprint.md')
PLACEHOLDER = '{Author name}, {affiliation or "Independent researcher"}, {contact email}'

ap = argparse.ArgumentParser()
ap.add_argument('--author', default='{Author name}')
ap.add_argument('--affiliation', default='{affiliation or "Independent researcher"}')
ap.add_argument('--email', default='{contact email}')
ap.add_argument('--out', default=os.path.join(HERE, 'venus_clouds_preprint.pdf'))
a = ap.parse_args()

text = open(SRC, encoding='utf-8').read()
if PLACEHOLDER in text:
    text = text.replace(PLACEHOLDER, f'{a.author}, {a.affiliation}, {a.email}')
elif any(v != ap.get_default(k) for k, v in vars(a).items() if k != 'out'):
    sys.exit('the preprint already has its author line; edit it in the Markdown instead of passing --author etc.')

with tempfile.TemporaryDirectory() as tmp:
    md = os.path.join(tmp, 'paper.md')
    html = os.path.join(tmp, 'paper.html')
    open(md, 'w', encoding='utf-8').write(text)
    subprocess.run(['pandoc', md, '-f', 'markdown-implicit_figures+implicit_figures', '-t', 'html5', '--standalone',
                    '--embed-resources', '--resource-path', REPORTS, '--css', os.path.join(HERE, 'paper.css'),
                    '--metadata', 'pagetitle=Venus\'s clouds show anomalies, not life', '-o', html], check=True)
    js = f'''
const {{chromium}} = require('playwright');
(async () => {{
  const b = await chromium.launch(); const p = await b.newPage();
  await p.goto('file://{html}', {{waitUntil: 'load'}});
  await p.pdf({{path: {a.out!r}, format: 'Letter', printBackground: true, preferCSSPageSize: true,
    displayHeaderFooter: true, headerTemplate: '<span></span>',
    footerTemplate: '<div style="font-size:8px;width:100%;text-align:center;color:#555"><span class=pageNumber></span> / <span class=totalPages></span></div>'}});
  await b.close();
}})();'''
    jsf = os.path.join(tmp, 'print.js')
    open(jsf, 'w').write(js)
    subprocess.run(['node', jsf], check=True)
print('wrote', a.out)
