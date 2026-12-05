"""File-based content loader. Everything comes from the /content folder — no database.

- content/profile.json, home.json, about.json : site-wide and page data
- content/projects.json, research.json        : lists of items (each needs a unique "slug")
- content/learning_stuff/<subject>/subject.json + *.md : subjects and their articles
"""
import json
import re
from html import escape
from pathlib import Path

import markdown
from django.conf import settings

CONTENT = Path(settings.CONTENT_DIR)
LEARNING = CONTENT / "learning_stuff"


def load_json(name, default=None):
    path = CONTENT / name
    if not path.exists():
        return default
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def get_profile():
    return load_json("profile.json", {})


def get_projects():
    return load_json("projects.json", [])


def get_research():
    return load_json("research.json", [])


def find(items, slug):
    return next((i for i in items if i.get("slug") == slug), None)


# ---------- Markdown ----------

_FRONT = re.compile(r"\A---\s*\n(.*?)\n---\s*\n", re.S)


def parse_front_matter(text):
    """Simple `key: value` front matter. `[a, b]` values become lists."""
    m = _FRONT.match(text)
    if not m:
        return {}, text
    meta = {}
    for line in m.group(1).splitlines():
        if ":" not in line:
            continue
        key, val = line.split(":", 1)
        val = val.strip().strip("\"'")
        if val.startswith("[") and val.endswith("]"):
            val = [v.strip().strip("\"'") for v in val[1:-1].split(",") if v.strip()]
        meta[key.strip()] = val
    return meta, text[m.end():]


_CODE = re.compile(r"(^```.*?^```|`[^`\n]+`)", re.S | re.M)
_MATH = re.compile(r"(\$\$.+?\$\$|\\[.+?\\]|\\(.+?\\)|(?<![\$\w])\$(?![\s$])[^$\n]+?(?<!\s)\$)", re.S)


def render_markdown(text):
    """Markdown -> HTML. Math ($...$, $$...$$) is protected from Markdown and rendered by KaTeX;
    fenced code gets `language-*` classes for highlight.js. Returns (html, toc_tokens)."""
    stash = []

    def keep(m):
        stash.append(m.group(0))
        return f"MATHSTASH{len(stash) - 1}END"

    parts = _CODE.split(text)
    text = "".join(p if i % 2 else _MATH.sub(keep, p) for i, p in enumerate(parts))
    md = markdown.Markdown(extensions=["fenced_code", "tables", "toc", "attr_list", "sane_lists", "md_in_html"])
    html = md.convert(text)
    html = re.sub(r"MATHSTASH(\d+)END", lambda m: escape(stash[int(m.group(1))], quote=False), html)
    return html, md.toc_tokens


# ---------- Learning Stuff ----------

def _slug(name):
    return name.replace("_", "-").lower()


def _articles(folder, subject_slug):
    arts = []
    for path in folder.glob("*.md"):
        meta, body = parse_front_matter(path.read_text(encoding="utf-8"))
        tags = meta.get("tags", [])
        arts.append({
            **meta,
            "slug": _slug(path.stem),
            "subject_slug": subject_slug,
            "title": meta.get("title") or path.stem.replace("_", " ").title(),
            "tags": tags if isinstance(tags, list) else [tags],
            "order": int(meta.get("order", 999)),
            "reading_time": max(1, round(len(body.split()) / 200)),
            "path": path,
        })
    return sorted(arts, key=lambda a: (a["order"], a["title"]))


def get_subjects():
    if not LEARNING.exists():
        return []
    subjects = []
    for folder in LEARNING.iterdir():
        meta_file = folder / "subject.json"
        if not (folder.is_dir() and meta_file.exists()):
            continue
        with open(meta_file, encoding="utf-8") as f:
            subj = json.load(f)
        slug = _slug(folder.name)
        subj.update(slug=slug, articles=_articles(folder, slug))
        subj.setdefault("title", folder.name.replace("_", " ").title())
        subjects.append(subj)
    return sorted(subjects, key=lambda s: (s.get("order", 999), s["title"]))


def get_subject(slug):
    return next((s for s in get_subjects() if s["slug"] == slug), None)


def render_article(article):
    _, body = parse_front_matter(article["path"].read_text(encoding="utf-8"))
    html, toc = render_markdown(body)
    return {**article, "html": html, "toc": toc}
