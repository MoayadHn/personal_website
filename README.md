# almohaishi.dev — Portfolio refresh (November 2026)

A focused, responsive portfolio with restrained light/dark design, animated code illustration, dynamic project catalogs, an About split-card silhouette, and a guided Q&A panel.

## Preview
Open `site/index.html` directly, or serve `site` locally with `python3 -m http.server 8080` while working from within `site`.

## Deploy via GitHub + Cloudflare Workers Builds
This repository is deployed using **Cloudflare Workers Builds** (Worker name `almohaishi-website`), not a Cloudflare Pages project. The plain HTML/CSS/JS source is served from `site/` through `wrangler.json`.

Cloudflare dashboard → Workers & Pages → `almohaishi-website` → Settings → Build:
1. Git production branch: `main`. Keep non-production branches as **Preview Builds**, not production.
2. Root directory: repository root (`/` or blank).
3. **Build command: blank** (this static site has no npm or framework build).
4. Production deploy command: `npx wrangler deploy`.
5. Preview command: `npx wrangler preview` (requires Worker Previews to be configured and enabled).
6. Ensure the Worker has the correct custom domain and enabled preview host as appropriate. Inspect build logs in Cloudflare if the checks fail.

The `wrangler.json` file defines the Worker name, `assets.directory = "./site"`, clean HTML paths, and `404.html` handling. Local testing: `npx wrangler dev` from the repository root. Preview builds should not replace the live `almohaishi.dev` production deployment. Keep Zoho MX records and the Netlify `prompt` CNAME untouched.

## Publishing content (projects, Project Lab, blog)
Everything is managed with one script, `manage.py` (Python 3, no dependencies):

```bash
python3 manage.py new project "My project" --category "AI tools" --summary "One sentence." --skills "Python,Docker" --demo https://example.com
python3 manage.py new lab     "Experiment" --summary "One sentence." --skills "Python"
python3 manage.py new post    "Article title" --summary "One sentence." --category "AI automation"
python3 manage.py check       # validate all content (exit code 1 on errors)
python3 manage.py build       # check, then rebuild site/assets/catalog.js and sitemap entries
```

- `new` adds an entry to `site/data/projects.json`, `lab.json` or `posts.json`. Images: put an SVG at `site/assets/projects/<slug>.svg`; otherwise a default illustration is used.
- `new post` also creates a draft page at `site/blog/<slug>/index.html`. Replace the `TODO` text with the article, then set `published: true`, `draft: false` and, after you have reviewed it, `reviewed: true` in `site/data/posts.json`.
- `check` reports missing fields, duplicate slugs, bad dates or links, missing images or pages, and leftover `TODO` text. Published posts that are not yet `reviewed` show a warning.
- Two most recent entries appear on the homepage automatically (based on date/updated, or catalog order if missing).

## Blog
`site/data/posts.json` contains two proposed articles, with individual static pages under `site/blog/`. Articles marked `published: true` and not marked `draft: true` are shown in the catalog. Both are explicitly marked `reviewed: false` in this pull request: the owner must review their technical accuracy and editorial voice **before merging into the production branch**. AI drafts and private notes must remain outside the public `site/` folder.

## Newsletter
Currently displays **Coming soon** only; no addresses are collected. Integrate a double-opt-in mailing provider and publish appropriate privacy information before enabling signups.

## About Q&A panel
The optional floating **Ask about my work** panel provides curated, rule-based responses drawn from public biography/project information. It is **not yet a generative AI chatbot**, makes no remote AI calls, and collects no user messages. The new curated questions include research, workflow automation, Prompt Studio, and FireFighter. A true AI assistant would require a separately secured backend, approved knowledge content, rate limits, privacy disclosures and an LLM provider.

## Before public launch
Verify the new `/impressum/` and `/privacy/` pages against the deployed infrastructure. The Impressum still **requires a complete postal address** and the privacy statement needs the actual host, retention, and processing details; see `site/LEGAL_PUBLICATION_CHECKLIST.md`. These pages are not a legal certification. Check desktop/mobile layouts and the accessibility of navigation, image descriptions and interactive controls.

## Changes in this refresh
- Shorter landing-page copy, prominent work links, and simpler supporting text.
- Two article pages on prompting/Prompt Studio and n8n/agentic idea evaluation.
- FireFighter archive placeholder in Project Lab, linked to its existing repository. No changes made to FireFighter.
- Expanded curated Q&A; dark/light theme retained.
- Privacy and Impressum navigation, with outstanding legally necessary details documented.

## Review before merging
Review blog claims and personal voice, the legal publication checklist, responsive navigation, all links, and the production deployment. The GitHub branch is a proposed update and is not evidence that the live domain has been deployed or visually browser-tested.

## Design direction: Editorial (test branch)
This branch restyles the site with the "Editorial" direction. Structure, content files and the publishing tool are the same as `main`. Visual ideas are adapted from Editorial by HTML5 UP (html5up.net, @ajlkn), CCA 3.0 (licence: html5up.net/license). Demo images from the template are not used.
