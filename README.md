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

## Postal address (Impressum and privacy)
The address is not stored in Git. `site/impressum/` and `site/privacy/` contain the placeholders `{{IMPRESSUM_ADDRESS}}` and `{{IMPRESSUM_ADDRESS_INLINE}}`. A small Worker (`worker/index.js`) runs first for those two pages and fills them in from the variable `IMPRESSUM_ADDRESS`.
- Cloudflare dashboard → Workers & Pages → `almohaishi-website` → Settings → Variables and Secrets → add `IMPRESSUM_ADDRESS` (type **Secret**), lines separated by `|`, e.g. `Street 1|12345 City`.
- `keep_vars: true` in `wrangler.json` keeps dashboard variables when a new build deploys.
- Local test with the address: put `IMPRESSUM_ADDRESS="Street 1|12345 City"` in `.dev.vars` (ignored by Git) and run `npx wrangler dev`. A plain `python3 -m http.server` preview shows the placeholder.
- Worker tests: `node worker/index.test.mjs`.

## Adding a project
Edit `site/data/projects.json` or `site/data/lab.json` and add an entry with fields `slug`, `title`, `category`, `summary`, `status`, `skills`, and optional `demo`, `date`, `updated`, and `image`.
- Use a local image such as `assets/projects/storynest.svg`. Add the corresponding file under `site/assets/projects/`.
- If no image is supplied, a default abstract software illustration is used.
- Run **`python3 update_catalog.py`** to update the self-contained catalog for file previews and deployments.
- Two most recent entries appear on the homepage automatically (based on date/updated, or catalog order if missing).
- Available live demos and public repositories link directly from project titles. Projects without a public link display descriptions without a misleading case-study link. Prompt Studio retains its live demo link.

## Blog
`site/data/posts.json` contains two proposed articles, with individual static pages under `site/blog/`. Articles marked `published: true` and not marked `draft: true` are shown in the catalog. Both are explicitly marked `reviewed: false` in this pull request: the owner must review their technical accuracy and editorial voice **before merging into the production branch**. AI drafts and private notes must remain outside the public `site/` folder.

## Newsletter
Currently displays **Coming soon** only; no addresses are collected. Integrate a double-opt-in mailing provider and publish appropriate privacy information before enabling signups.

## About Q&A panel
The optional floating **Ask about my work** panel provides curated, rule-based responses drawn from public biography/project information. It is **not yet a generative AI chatbot**, makes no remote AI calls, and collects no user messages. The new curated questions include research, workflow automation, Prompt Studio, and FireFighter. A true AI assistant would require a separately secured backend, approved knowledge content, rate limits, privacy disclosures and an LLM provider.

## Before public launch
The Impressum and privacy notice are filled in (Cloudflare hosting, Zoho EU email; the address comes from the `IMPRESSUM_ADDRESS` variable). Re-check them when hosting, email or site features change; see `docs/LEGAL_PUBLICATION_CHECKLIST.md`. They are not legal advice.

## Changes in this refresh
- Shorter landing-page copy, prominent work links, and simpler supporting text.
- Two article pages on prompting/Prompt Studio and n8n/agentic idea evaluation.
- FireFighter archive placeholder in Project Lab, linked to its existing repository. No changes made to FireFighter.
- Expanded curated Q&A; dark/light theme retained.
- Privacy and Impressum navigation, with outstanding legally necessary details documented.

## Review before merging
Review blog claims and personal voice, the legal publication checklist, responsive navigation, all links, and the production deployment. The GitHub branch is a proposed update and is not evidence that the live domain has been deployed or visually browser-tested.
