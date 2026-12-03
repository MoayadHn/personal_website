#!/usr/bin/env python3
"""Publish and validate portfolio projects, Project Lab items and blog posts.

Commands (run from the repository root):

  python3 manage.py new project "Title" [--slug slug] [--category X] [--summary "..."]
  python3 manage.py new lab     "Title" [--slug slug] [--category X] [--summary "..."]
  python3 manage.py new post    "Title" [--slug slug] [--category X] [--summary "..."]
  python3 manage.py check       # validate content; exits 1 on errors
  python3 manage.py build       # check, then rebuild site/assets/catalog.js and sitemap entries

`new` adds an entry to site/data/*.json. For a post it also creates a draft page
at site/blog/<slug>/index.html. Drafts stay hidden until published: true and
draft: false are set, and reviewed: true is set after you have read the article.
"""
import argparse
import datetime as dt
import html
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
SITE = ROOT / "site"
DATA = SITE / "data"
SLUG_RE = re.compile(r"^[a-z0-9-]+$")
DATE_RE = re.compile(r"^\d{4}-\d{2}-\d{2}$")
HTTPS_RE = re.compile(r"^https://[a-z0-9.-]+(/|$)", re.I)
BASE_URL = "https://almohaishi.dev/"

REQUIRED = {
    "projects": ["slug", "title", "category", "summary", "status", "skills"],
    "lab": ["slug", "title", "category", "summary", "status", "skills"],
    "posts": ["slug", "url", "title", "category", "summary", "highlight", "date",
              "readingTime", "published", "draft", "reviewed"],
}
DATA_FILES = {"project": "projects", "lab": "lab", "post": "posts"}


def load(name):
    return json.loads((DATA / f"{name}.json").read_text(encoding="utf-8"))


def save(name, items):
    (DATA / f"{name}.json").write_text(
        json.dumps(items, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def slugify(text):
    slug = re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")
    return slug or "untitled"


def post_page(title, summary, category, slug):
    t = html.escape(title)
    s = html.escape(summary)
    c = html.escape(category)
    return f"""<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><meta name="theme-color" content="#f4f7fb"><meta name="description" content="{s}"><link rel="icon" type="image/svg+xml" href="../../favicon.svg"><link rel="stylesheet" href="../../assets/site.css"><title>{t} | Moayad Almohaishi</title><script src="../../assets/theme.js"></script><script src="../../assets/catalog.js" defer></script><script src="../../assets/site.js" defer></script></head><body>
<header class="site-header"><div class="shell header-inner"><a href="../../" class="brand"><span class="brand-mark">M.</span><span>Moayad Almohaishi</span></a><nav class="nav" id="nav" aria-label="Main navigation"><a href="../../">Home</a><a href="../../projects/">Projects</a><a href="../../lab/">Project Lab</a><a href="../../blog/" aria-current="page">Blog</a><a href="../../about/">About</a><a class="nav-mobile-contact" href="mailto:moayad@almohaishi.dev">Contact me ↗</a></nav><div class="header-actions"><button id="theme-toggle" class="icon-btn" aria-label="Switch theme" title="Toggle light/dark">☾</button><button class="menu-btn" id="menu-toggle" aria-label="Open navigation" aria-expanded="false">☰</button><a href="mailto:moayad@almohaishi.dev" class="contact-btn">Contact me ↗</a></div></div></header>
<main class="shell page-main article-page"><article><header class="article-heading"><p class="eyebrow">{c}</p><h1>{t}</h1><p class="article-lead">{s}</p><div class="article-meta">Draft</div></header><div class="article-body">
<!-- TODO: write the article body. Use <h2> for sections and <p> for paragraphs. -->
<h2>Introduction</h2><p>Write the first paragraph here.</p>
</div></article></main><footer class="shell footer"><span>© 2026 Moayad Almohaishi</span><div class="footer-links"><a href="https://github.com/moayadhn" target="_blank" rel="noopener noreferrer">GitHub</a><a href="mailto:moayad@almohaishi.dev">Email</a><a href="../../privacy/">Privacy</a><a href="../../impressum/">Impressum</a></div></footer></body></html>
"""


def cmd_new(args):
    kind = args.kind
    name = DATA_FILES[kind]
    items = load(name)
    slug = args.slug or slugify(args.title)
    if not SLUG_RE.match(slug):
        sys.exit(f"Slug must use only a-z, 0-9 and hyphens: {slug!r}")
    if any(item.get("slug") == slug for item in items):
        sys.exit(f"An entry with slug {slug!r} already exists in {name}.json")
    category = args.category or ("Writing" if kind == "post" else "Software")
    summary = args.summary or "One sentence describing this item."
    today = dt.date.today().isoformat()
    if kind == "post":
        url = f"blog/{slug}/"
        if (SITE / url / "index.html").exists():
            sys.exit(f"Page already exists: site/{url}index.html")
        entry = {
            "slug": slug, "url": url, "title": args.title, "category": category,
            "summary": summary, "highlight": args.highlight or summary[:40],
            "date": today, "readingTime": "5 min read",
            "published": False, "draft": True, "reviewed": False,
        }
        page = SITE / url / "index.html"
        page.parent.mkdir(parents=True, exist_ok=True)
        page.write_text(post_page(args.title, summary, category, slug), encoding="utf-8")
        print(f"Created draft page: site/{url}index.html")
    else:
        entry = {
            "slug": slug, "title": args.title, "category": category,
            "summary": summary, "status": args.status or "In progress",
            "skills": [s.strip() for s in (args.skills or "").split(",") if s.strip()] or ["TODO"],
            "image": f"assets/projects/{slug}.svg" if (SITE / "assets/projects" / f"{slug}.svg").exists()
            else "assets/projects/default.svg",
            "highlight": args.highlight or category,
        }
        if args.demo:
            entry["demo"] = args.demo
        if args.repo:
            entry["repo"] = args.repo
    items.append(entry)
    save(name, items)
    print(f"Added {kind} '{args.title}' (slug: {slug}) to site/data/{name}.json")
    print("Next: edit the entry if needed, run `python3 manage.py check`, then `python3 manage.py build`.")


def check():
    errors, warnings = [], []
    data = {}
    for name in REQUIRED:
        try:
            data[name] = load(name)
        except (OSError, json.JSONDecodeError) as exc:
            errors.append(f"{name}.json: cannot be read ({exc})")
            data[name] = []
            continue
        if not isinstance(data[name], list):
            errors.append(f"{name}.json: must be a list")
            data[name] = []
    seen = {}
    for name, items in data.items():
        for i, item in enumerate(items):
            label = f"{name}[{i}] ({item.get('slug', '?')})"
            for field in REQUIRED[name]:
                if field not in item or item[field] in ("", None, []):
                    errors.append(f"{label}: missing field '{field}'")
            slug = item.get("slug", "")
            if slug and not SLUG_RE.match(slug):
                errors.append(f"{label}: slug must use only a-z, 0-9 and hyphens")
            if slug in seen:
                errors.append(f"{label}: duplicate slug (also in {seen[slug]})")
            seen.setdefault(slug, name)
            if "date" in item and not DATE_RE.match(str(item["date"])):
                errors.append(f"{label}: date must be YYYY-MM-DD")
            for key in ("demo", "repo"):
                if item.get(key) and not HTTPS_RE.match(item[key]):
                    errors.append(f"{label}: {key} must be an https:// URL")
            image = item.get("image")
            if image and not (SITE / image).exists():
                errors.append(f"{label}: image file not found: site/{image}")
            if name == "posts":
                url = item.get("url", "")
                if url and not re.match(r"^blog/[a-z0-9-]+/$", url):
                    errors.append(f"{label}: url must look like blog/<slug>/")
                page = SITE / url / "index.html" if url else None
                if item.get("published") is True and item.get("draft") is not True:
                    if page is None or not page.exists():
                        errors.append(f"{label}: published but page missing: site/{url}index.html")
                    elif "TODO" in page.read_text(encoding="utf-8"):
                        errors.append(f"{label}: page still contains TODO placeholder text")
                    if item.get("reviewed") is not True:
                        warnings.append(f"{label}: published but reviewed is false")
    sitemap = (SITE / "sitemap.xml").read_text(encoding="utf-8")
    for item in data["posts"]:
        if item.get("published") is True and item.get("draft") is not True:
            if f"{BASE_URL}{item.get('url', '')}" not in sitemap:
                warnings.append(f"sitemap.xml is missing {BASE_URL}{item.get('url', '')} (run build)")
    for msg in errors:
        print("ERROR  ", msg)
    for msg in warnings:
        print("WARNING", msg)
    counts = {k: len(v) for k, v in data.items()}
    print(f"Checked {counts['projects']} projects, {counts['lab']} lab items, {counts['posts']} posts: "
          f"{len(errors)} error(s), {len(warnings)} warning(s).")
    return not errors


def build_catalog():
    items = {k: load(k) for k in REQUIRED}
    body = "window.SITE_CATALOG = " + json.dumps(items, ensure_ascii=False, separators=(",", ":")) + ";\n"
    (SITE / "assets" / "catalog.js").write_text(body, encoding="utf-8")
    print("Wrote site/assets/catalog.js")


def build_sitemap():
    path = SITE / "sitemap.xml"
    text = path.read_text(encoding="utf-8")
    today = dt.date.today().isoformat()
    added = []
    for post in load("posts"):
        if post.get("published") is True and post.get("draft") is not True:
            loc = f"{BASE_URL}{post['url']}"
            if loc not in text:
                added.append(f"  <url><loc>{loc}</loc><lastmod>{today}</lastmod></url>")
    if added:
        text = text.replace("</urlset>", "\n".join(added) + "\n</urlset>")
        path.write_text(text, encoding="utf-8")
        print(f"Added {len(added)} URL(s) to site/sitemap.xml")


def cmd_check(_args):
    sys.exit(0 if check() else 1)


def cmd_build(_args):
    if not check():
        sys.exit("Build stopped: fix the errors above first.")
    build_catalog()
    build_sitemap()


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = parser.add_subparsers(dest="command", required=True)
    new = sub.add_parser("new", help="add a project, lab item or post")
    new.add_argument("kind", choices=["project", "lab", "post"])
    new.add_argument("title")
    new.add_argument("--slug")
    new.add_argument("--category")
    new.add_argument("--summary")
    new.add_argument("--highlight")
    new.add_argument("--status")
    new.add_argument("--skills", help="comma-separated list")
    new.add_argument("--demo", help="https link to a live demo")
    new.add_argument("--repo", help="https link to source code")
    new.set_defaults(func=cmd_new)
    sub.add_parser("check", help="validate content").set_defaults(func=cmd_check)
    sub.add_parser("build", help="check and rebuild catalog and sitemap").set_defaults(func=cmd_build)
    args = parser.parse_args()
    args.func(args)


if __name__ == "__main__":
    main()
