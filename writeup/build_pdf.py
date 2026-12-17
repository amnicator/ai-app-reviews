"""Build writeup/DD_final_project_writeup.pdf (and the same page as .html): the Executive Summary and the Appendix, with figures, in one document.

Run from the project folder after final_project.ipynb has written writeup/figures/:
    python writeup/build_pdf.py
Needs the `markdown` package and Chrome or Edge (used headless to print the page to PDF).
"""
import base64, os, re, shutil, subprocess, sys
import markdown
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
FIG = os.path.join(HERE, "figures")
OUT_PDF = os.path.join(HERE, "DD_final_project_writeup.pdf")
OUT_HTML = os.path.join(HERE, "DD_final_project_writeup.html")


def img(name):
    with open(os.path.join(FIG, name), "rb") as f:
        return "data:image/png;base64," + base64.b64encode(f.read()).decode()


def split_figures(md_text):
    """Split the trailing 'Figures (files in ...)' list off a draft; return body and [(label, file, caption)]."""
    body, _, tail = md_text.partition("\n---\n")
    figs = []
    for line in tail.splitlines():
        m = re.match(r"\s*(?:-\s*)?(A?\d+)[.\s]\s*`([^`]+)`:\s*(.+)", line)
        if m:
            figs.append(m.groups())
    return body, figs


def figure_html(label, file, caption):
    # width in proportion to the aspect ratio, so every figure prints at about the same height
    w, h = Image.open(os.path.join(FIG, file)).size
    width = f"{min(100, round(36 * w / h))}%"
    cap = caption[0].upper() + caption[1:]
    return (f'<figure style="width:{width}"><img src="{img(file)}">'
            f"<figcaption><b>Figure {label}.</b> {cap}.</figcaption></figure>")


def to_html(md_text):
    # Python-Markdown needs a blank line before a list; the drafts (written for GitHub) do not always have one
    md_text = re.sub(r"(?m)^((?![-*] |\d+\. ).+)\n(?=[-*] |\d+\. )", r"\1\n\n", md_text)
    return markdown.markdown(md_text, extensions=["tables", "sane_lists"])


es_md, es_figs = split_figures(open(os.path.join(HERE, "executive_summary.md"), encoding="utf-8").read())
ap_md, ap_figs = split_figures(open(os.path.join(HERE, "appendix.md"), encoding="utf-8").read())

# Executive Summary: text, then its figures; the two wide ones first so the two narrower ones share a row.
wide = lambda f: (lambda s: s[0] / s[1])(Image.open(os.path.join(FIG, f)).size) >= 2.2
es_order = [x for x in es_figs if wide(x[1])] + [x for x in es_figs if not wide(x[1])]
es_html = to_html(es_md) + '<div class="grid">' + "".join(figure_html(l, f, c) for l, f, c in es_order) + "</div>"

# Appendix: each figure goes at the end of the section that first refers to it.
ap_sections = re.split(r"(?m)^(?=## )", ap_md)
placed = []
for label, file, caption in ap_figs:
    for i, sec in enumerate(ap_sections):
        if re.search(rf"Figures? [^.\n]*\b{label}\b|Figure {label}\b", sec):
            placed.append((i, label, file, caption))
            break
ap_html = ""
for i, sec in enumerate(ap_sections):
    ap_html += to_html(sec)
    figs_here = [p for p in placed if p[0] == i]
    if figs_here:
        ap_html += '<div class="grid">' + "".join(figure_html(l, f, c) for _, l, f, c in figs_here) + "</div>"
missing = {l for l, _, _ in ap_figs} - {p[1] for p in placed}
if missing:
    sys.exit(f"Appendix figures never referenced in the text: {missing}")

CSS = """
@page { size: Letter; margin: 0.7in 0.75in; }
body { font-family: Calibri, 'Segoe UI', Arial, sans-serif; font-size: 10.5pt; line-height: 1.35; color: #111; }
h1 { font-size: 16pt; margin: 0 0 4pt; }
h2 { font-size: 12pt; margin: 12pt 0 3pt; }
p { margin: 4pt 0; }
ul, ol { margin: 3pt 0 3pt 0; padding-left: 20pt; }
li { margin: 1pt 0; }
code { font-family: Consolas, monospace; font-size: 9.5pt; }
table { border-collapse: collapse; margin: 6pt 0; font-size: 9.5pt; break-inside: avoid; }
th, td { border-bottom: 1px solid #bbb; padding: 2pt 8pt; text-align: left; }
th { border-bottom: 1.5px solid #333; }
.grid { display: flex; flex-wrap: wrap; justify-content: center; gap: 10pt 4%; margin-top: 8pt; }
figure { margin: 0; break-inside: avoid; }
figure img { width: 100%; }
figcaption { font-size: 9pt; color: #333; margin-top: 2pt; }
.pagebreak { break-before: page; }
"""

html = (f"<!doctype html><html><head><meta charset='utf-8'><title>Why do users give AI assistant apps 1-2 stars? Executive Summary and Appendix</title>"
        f"<style>{CSS}</style></head><body>{es_html}<div class='pagebreak'></div>{ap_html}</body></html>")
with open(OUT_HTML, "w", encoding="utf-8") as f:
    f.write(html)

browsers = [shutil.which(b) for b in ("chrome", "msedge", "google-chrome", "chromium")] + [
    r"C:\Program Files\Google\Chrome\Application\chrome.exe",
    r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"]
browser = next((b for b in browsers if b and os.path.exists(b)), None)
if browser is None:
    sys.exit(f"No Chrome/Edge found; open {OUT_HTML} and print it to PDF instead.")
subprocess.run([browser, "--headless=new", "--disable-gpu", "--no-pdf-header-footer",
                f"--print-to-pdf={OUT_PDF}", "file:///" + OUT_HTML.replace(os.sep, "/")], check=True,
               stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
print("Wrote", OUT_PDF, "and", OUT_HTML)
