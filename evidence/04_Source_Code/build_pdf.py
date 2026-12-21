#!/usr/bin/env python3
"""Typeset the thesis package to PDF via pandoc HTML + WeasyPrint."""
import subprocess, os
from weasyprint import HTML

BASE = os.path.dirname(os.path.abspath(__file__))
os.chdir(BASE)

CSS = """
@page {
  size: A4;
  margin: 22mm 20mm 20mm 20mm;
  @bottom-center { content: counter(page); font-family: "DejaVu Serif"; font-size: 9pt; color: #555; }
  @top-right { content: string(chapter); font-family: "DejaVu Serif"; font-size: 8pt; color: #777; }
}
@page titlepage { @bottom-center { content: ""; } @top-right { content: ""; } }
@page front {
  @bottom-center { content: counter(page); font-family: "DejaVu Serif"; font-size: 9pt; color: #555; }
  @top-right { content: ""; }
}
@page :first { @bottom-center { content: ""; } @top-right { content: ""; } }
body { font-family: "DejaVu Serif", serif; font-size: 10.5pt; line-height: 1.55; color: #111; }
.frontmatter { page: front; }
.body-start { break-before: page; }
h1 { font-size: 16pt; line-height: 1.25; margin: 0 0 14pt 0; string-set: chapter content();
     page-break-before: always; break-before: page; }
h2 { font-size: 12.5pt; margin: 18pt 0 6pt; break-after: avoid; }
h3 { font-size: 11pt; margin: 14pt 0 4pt; break-after: avoid; }
p { margin: 0 0 7pt 0; text-align: justify; hyphens: auto; }
figcaption { font-size: 8.8pt; line-height: 1.35; color: #333; text-align: left; }
figure { margin: 10pt 0 12pt; break-inside: avoid; page-break-inside: avoid; text-align: center; }
figure img { max-width: 100%; }
figcaption { margin-top: 5pt; }
table { border-collapse: collapse; width: 100%; font-size: 8.6pt; margin: 6pt 0 12pt; }
thead { display: table-header-group; }
tr { break-inside: avoid; page-break-inside: avoid; }
th, td { border: 0.4pt solid #666; padding: 3pt 4pt; text-align: left; vertical-align: top; }
th { background: #eeeeee; font-weight: bold; }
p.tabcap { font-size: 9.2pt; font-weight: bold; margin: 12pt 0 3pt; break-after: avoid; page-break-after: avoid; }
p.note { font-size: 8.8pt; color: #444; }
table.narrow { width: 68%; }
.refs p { padding-left: 8mm; text-indent: -8mm; margin-bottom: 6pt; }
caption { caption-side: top; text-align: left; font-weight: bold; font-size: 9.2pt;
          padding: 8pt 0 3pt; break-after: avoid; }
table { break-inside: auto; }
.keep { break-inside: avoid; page-break-inside: avoid; }
hr { border: 0; border-top: 0.5pt solid #bbb; margin: 12pt 0; }
blockquote { margin: 6pt 0 6pt 12pt; padding-left: 8pt; border-left: 2pt solid #ccc; font-size: 9.6pt; }
code { font-family: "DejaVu Sans Mono"; font-size: 8.6pt; }
pre { white-space: pre-wrap; word-break: break-all; font-family: "DejaVu Sans Mono"; font-size: 7.6pt; background: #f5f5f5; padding: 3pt 5pt; margin: 2pt 0 8pt; break-inside: avoid; }
pre code { font-size: 7.6pt; }
ul, ol { margin: 0 0 8pt 16pt; }
li { margin-bottom: 3pt; }
.titlepage { text-align: center; page: titlepage; break-after: page; }
.titlepage .rule { border-top: 1pt solid #111; width: 55mm; margin: 18mm auto 12mm; }
.titlepage p, .titlepage div { text-align: center; }
.titlepage .t1 { font-size: 24pt; font-weight: bold; line-height: 1.28; margin: 48mm 0 0; }
.titlepage .t2 { font-size: 13.5pt; font-style: italic; margin-top: 7mm; }
.titlepage .t3 { font-size: 12pt; margin-top: 24mm; }
.titlepage .t4 { font-size: 10.5pt; margin-top: 3mm; }
.titlepage .t5 { font-size: 10pt; margin-top: 26mm; color: #333; font-style: italic; }
.toc { page: front; }
.abstract p { font-size: 9.9pt; line-height: 1.42; margin-bottom: 5pt; }
.toc nav ul { margin-top: 4pt; }
.toc nav > ul > li { font-weight: bold; }
.toc nav > ul > li > a { font-size: 10.8pt; }
.toc h1 { break-before: page; }
.toc nav ul { list-style: none; margin: 0; padding: 0; }
.toc nav li { margin: 3pt 0; }
.toc nav a { text-decoration: none; color: #111; }
.toc nav a::after { content: " " leader('.') " " target-counter(attr(href), page); }
"""

PARTS = [
    ("00_Front_Matter", "Front_Matter.md"),
    ("01_Introduction", "Introduction.md"),
    ("02_Chapter1", "Chapter1_Methodology.md"),
    ("03_Chapter2", "Chapter2_Results.md"),
    ("04_Chapter3", "Chapter3_Synthesis.md"),
    ("05_Chapter4", "Chapter4_Discussion.md"),
    ("06_Chapter5", "Chapter5_Conclusion.md"),
    ("07_References", "References.md"),
    ("08_AppendixA", "AppendixA_Search_Architecture.md"),
    ("09_AppendixC", "AppendixC_References.md"),
    ("10_AppendixD", "AppendixD_PRISMA.md"),
]

TITLEPAGE = """
<div class="titlepage">
  <p class="t1">ERP-Enabled Process Agility</p>
  <p class="t2">A Systematic Literature Review of How Technology and<br>Organisational Conditions Shape the Adaptability<br>of ERP-Supported Business Processes</p>
  <div class="rule"></div>
  <p class="t3">Ajugonyi Ekwebe Phelim</p>
  <p class="t4">Master's thesis submitted in partial fulfilment of the requirements<br>
     for the degree of Master of Management of Information Systems</p>
  <p class="t4" style="margin-top:10mm">Supervisor: Dr Popovs</p>
  <p class="t4">Antwerp, December 2026</p>
</div>
"""


def md_to_html(md):
    out = subprocess.run(["pandoc", md, "-f", "markdown", "-t", "html5",
                          "--mathml", "--resource-path=."],
                         capture_output=True, text=True, check=True).stdout
    import re
    out = re.sub(r"<colgroup>.*?</colgroup>\s*", "", out, flags=re.S)

    def narrow(m):
        tbl = m.group(0)
        ncol = len(re.findall(r"<th[ >]", tbl.split("</thead>")[0]))
        if ncol == 2:
            return tbl.replace("<table>", '<table class="narrow">', 1)
        return tbl
    out = re.sub(r"<table>.*?</table>", narrow, out, flags=re.S)

    def capmove(m):
        cap, tbl = m.group(1), m.group(2)
        return tbl + "<caption>" + cap + "</caption>"
    out = re.sub(r"<p><strong>(Table [^<]{1,160}?)</strong></p>\s*(<table[^>]*>)",
                 capmove, out)

    def keep(m):
        tbl = m.group(0)
        return '<div class="keep">' + tbl + "</div>" if tbl.count("<tr") <= 6 else tbl
    out = re.sub(r"<table.*?</table>", keep, out, flags=re.S)
    def keephead(m):
        return ('<div class="keep">' + m.group(1) + m.group(2) + "</div>") if m.group(2).count("<tr") <= 3 else m.group(0)
    out = re.sub(r"(<h[23][^>]*>(?:(?!</h[23]>).)*</h[23]>\s*)(<table(?:(?!</table>).)*</table>)",
                 keephead, out, flags=re.S)
    return out


def front_parts():
    s = open("Front_Matter.md").read()
    body = s.split("---", 1)[1] if s.startswith("#") and "\n---\n" in s else s
    body = s[s.index("\n---\n") + 5:]
    pre, post = body.split("<!--TOC-->")
    return pre, post


def toc_html():
    out = subprocess.run(["pandoc", *[md for _, md in PARTS[1:]], "-f", "markdown",
                          "-t", "html5", "--standalone", "--toc", "--toc-depth=1", "--resource-path=."],
                         capture_output=True, text=True, check=True).stdout
    i, j = out.find("<nav"), out.find("</nav>") + 6
    nav = out[i:j] if i >= 0 else ""
    return f'<div class="toc"><h1 id="contents">Contents</h1>{nav}</div>'


def html_section(fragment):
    return subprocess.run(["pandoc", "-f", "html", "-t", "html5"], input=fragment,
                          capture_output=True, text=True, check=True).stdout


def build(components, out, title):
    doc = (f'<!DOCTYPE html><html lang="en"><head><meta charset="utf-8">'
           f'<title>{title}</title><style>{CSS}</style></head><body>'
           + "\n".join(components) + "</body></html>")
    os.makedirs("build", exist_ok=True)
    open(os.path.join("build", os.path.basename(out) + ".html"), "w").write(doc)
    HTML(string=doc, base_url=BASE).write_pdf(out)
    print("wrote", out)


pre, post = front_parts()

# ---- individual section PDFs
for name, md in PARTS:
    if md == "Front_Matter.md":
        build([TITLEPAGE, f'<div class="frontmatter">{md_to_html(md)}</div>'],
              f"typeset/{name}.pdf", name)
    else:
        build([md_to_html(md)], f"typeset/{name}.pdf", name)

# ---- combined package
fm_html = md_to_html("Front_Matter.md").replace("<!--TOC-->", '<div id="tocmarker"></div>')
head, tail = fm_html.split('<div id="tocmarker"></div>', 1)
abstract_block = head[head.find(chr(60)+"h2 id=\"abstract\""):]

components = [TITLEPAGE,
              f'<div class="frontmatter abstract">{abstract_block}</div>',
              toc_html(),
              f'<div class="frontmatter">{tail}</div>']
for name, md in PARTS[1:]:
    components.append(md_to_html(md))

build(components, "typeset/Thesis_Draft_Introduction_to_Chapter_5.pdf",
      "ERP-Enabled Process Agility")
