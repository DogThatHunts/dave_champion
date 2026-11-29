"""Build the full digest page from its Markdown: video_synthesis/DAVE_CHAMPION_FULL_DIGEST.md ->
build/dave-champion-full-digest.html (git-ignored).

The page is published in DogThatHunts/transcript-summaries (docs/dave-champion-full-digest.html), not here. Until
2026-11-28 it was hand-built; this script does the same steps, so it can be rebuilt after any change to the Markdown
(including `cite refresh --apply --build`, which runs it from projects.json and stages the result, the live copy and
a diff under _citation-register/refresh_out/dave_champion/ for pushing):
  - Markdown -> HTML with the publisher's converter (Python-Markdown, extensions extra + sane_lists, every link
    opening in a new tab), which is how the page was first made;
  - the Markdown's # title is dropped (the hero carries it);
  - confidence labels become coloured badges: the legend's **High** / **Medium** / **Low**, and each finding's
    trailing [High], [Medium-High — claim vs. source], [Medium, new to this batch] ... (the extra words follow the
    badge in italics);
  - head, hero and footer come from tools/digest_template.html (the page's own, split at <!-- BODY -->).
Content (wording, links) lives only in the Markdown. Run with an interpreter that has `markdown`:
  ~/Projects/transcription-agent/mac-poller/.venv/bin/python tools/build_digest.py [out.html]
"""
import re
import sys
from pathlib import Path

import markdown

ROOT = Path(__file__).resolve().parent.parent
MD = ROOT / "video_synthesis/DAVE_CHAMPION_FULL_DIGEST.md"
TEMPLATE = ROOT / "tools/digest_template.html"
OUT = ROOT / "build/dave-champion-full-digest.html"
COLOURS = {"HIGH": "#b25555", "MEDIUM": "#c48a4f", "LOW": "#6b9e7a"}   # by the label's last part: MEDIUM-HIGH is red
LABEL = r"(High|Medium-High|Medium|Low-Medium|Low)"


def badge(label: str) -> str:
    label = label.upper()
    return f'<span class="conf-badge" style="background:{COLOURS[label.split("-")[-1]]}">{label}</span>'


def finding(m) -> str:
    extra = m.group(2)
    return badge(m.group(1)) + (f" <em>{extra}</em>" if extra else "") + "</strong>"


def build(md_text: str) -> str:
    body = markdown.markdown(md_text, extensions=["extra", "sane_lists"])
    body = re.sub(r"<a (href=)", r'<a target="_blank" rel="noopener" \1', body)
    body = re.sub(r"\A<h1>.*?</h1>\n", "", body)
    body = re.sub(rf"<strong>{LABEL}</strong>(?= =)", lambda m: badge(m.group(1)), body)            # the legend
    body = re.sub(rf"\[{LABEL}(?:(?: —|,) ([^\]]+))?\]</strong>", finding, body)                   # each finding
    head, foot = TEMPLATE.read_text(encoding="utf-8").split("<!-- BODY -->\n")
    return head + body + "\n" + foot


if __name__ == "__main__":
    out = Path(sys.argv[1]) if len(sys.argv) > 1 else OUT
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(build(MD.read_text(encoding="utf-8")), encoding="utf-8")
    print(f"wrote {out}")
