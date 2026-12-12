#!/usr/bin/env python3
"""Build index.html from index.json. Run from anywhere: python3 -I _tools/build_index.py"""
import json, os, html
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
data = json.load(open(os.path.join(ROOT, "index.json"), encoding="utf-8"))
cats, files = data["categories"], data["files"]
e = html.escape

def size(n):
    for u in ("B", "KB", "MB", "GB"):
        if n < 1024 or u == "GB":
            return f"{n:.0f} {u}" if u == "B" else f"{n:.1f} {u}"
        n /= 1024

# group top-level section -> subcategory -> files
tree = {}
for f in files:
    parts = f["category"].split("/")
    tree.setdefault(parts[0], {}).setdefault(f["category"], []).append(f)

def top_label(k):
    return cats.get(k) or k.split("-", 1)[-1].replace("-", " ").title()

out = []
toc = []
for top in sorted(tree):
    sid = top
    toc.append(f'<li><a href="#{e(sid)}">{e(top_label(top))}</a> <span>({sum(len(v) for v in tree[top].values())})</span></li>')
    out.append(f'<section id="{e(sid)}"><h2>{e(top_label(top))}</h2>')
    for sub in sorted(tree[top]):
        if sub != top:
            out.append(f"<h3>{e(cats.get(sub, sub.rsplit('/', 1)[-1].replace('-', ' ').title()))}</h3>")
        out.append("<ul>")
        for f in tree[top][sub]:
            note = f' <em class="note">{e(f["note"])}</em>' if f.get("note") else ""
            desc = f' &mdash; {e(f["description"])}' if f.get("description") else ""
            out.append(
                f'<li data-s="{e((f["title"] + " " + f["description"]).lower())}">'
                f'<a href="{e(f["path"])}">{e(f["title"])}</a>{desc}{note} '
                f'<span class="meta">{e(f["format"])}, {size(f["bytes"])}</span></li>')
        out.append("</ul>")
    out.append("</section>")

page = f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Reference files index</title>
<style>
body{{font:16px/1.5 system-ui,sans-serif;max-width:56rem;margin:2rem auto;padding:0 1rem;color:#222}}
h1{{margin-bottom:.2rem}} h2{{margin-top:2.2rem;border-bottom:1px solid #ccc;padding-bottom:.2rem}}
h3{{margin:1.2rem 0 .2rem;font-size:1.05rem;color:#444}}
ul{{padding-left:1.2rem}} li{{margin:.25rem 0}} .meta{{color:#777;font-size:.85em;white-space:nowrap}}
.note{{color:#8a5a00;font-size:.9em}} nav ul{{columns:2;list-style:none;padding:0}}
nav span{{color:#777}} #q{{width:100%;padding:.5rem;font-size:1rem;margin:1rem 0}}
.disclaimer{{background:#f5f5f5;padding:.7rem 1rem;border-radius:6px;font-size:.92rem}}
</style></head><body>
<h1>Reference files</h1>
<p class="disclaimer">A collection of court opinions, Treasury Decisions, forms, books, research papers and templates.
For educational and research purposes only; not legal or tax advice. Some items are copyrighted works hosted at the repository owner's decision and are marked as such.</p>
<input id="q" type="search" placeholder="Filter files&hellip;" aria-label="Filter files">
<nav><ul>{''.join(toc)}</ul></nav>
{''.join(out)}
<script>
const q=document.getElementById('q');
q.addEventListener('input',()=>{{const t=q.value.toLowerCase();
document.querySelectorAll('li[data-s]').forEach(li=>li.hidden=t&&!li.dataset.s.includes(t));}});
</script>
</body></html>
"""
open(os.path.join(ROOT, "index.html"), "w", encoding="utf-8").write(page)
print("wrote index.html,", len(files), "files")
