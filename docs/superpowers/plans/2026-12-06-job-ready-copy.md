# Job-ready copy and content Implementation Plan

> Executed natively in one session (owner said "start"). Steps use checkbox syntax.

**Goal:** Make almohaishi.dev read as a short, specific, human portfolio for AI automation / LLM application roles (remote in Germany or near Bayreuth).

**Architecture:** Static site in `site/`. Copy lives in page HTML, `site/data/*.json` and the `answers` map in `site/assets/site.js`. `python3 update_catalog.py` regenerates `site/assets/catalog.js` from the JSON.

**Spec:** side-session notes `personal-website-review-2026-12-06.md` (review, rewrites table, Notion update).

## Global Constraints
- Branch `job-ready` from `main`; do not push, do not touch `main`.
- Keep main's design (no Stellar CSS). No new dependencies.
- Copy rules: headings 1–4 words; every sentence names a real thing; no "bridging", "seamless", "real problems", "not X, it's Y".
- Never claim clients, production use or certificates the Candidate Profile does not support.

## Review Focus
- Project cards with a new `details` field must still render when `details` is missing (old entries).
- Mobile (≤740px) layout of the new Publications list and project details.
- All internal links still resolve (no link to removed pages).
- Dark mode contrast of new elements.
- catalog.js in sync with JSON (`update_catalog.py` output equals committed file).

### Task 1: Home, About, Contact, FAQ copy
- [ ] `site/index.html`: eyebrow "AI automation · LLM applications", h1 "I'm Moayad. I build AI automations and LLM tools.", intro naming Bayreuth research, n8n and Prompt Studio; meta description to match.
- [ ] `site/about/index.html`: h1 "About me"; h2 "Background"; bio paragraphs rewritten; add Experience list (role, place, dates) and Publications list (2 papers with DOI links); focus fact "AI automation · LLMs · Knowledge graphs".
- [ ] `site/contact/index.html`: h1 "Contact"; line stating open to AI automation roles (remote / near Bayreuth) and small freelance projects.
- [ ] `site/assets/site.js` `answers`: plain, specific answers; disclaimer "Short answers I wrote myself." in every page.
- [ ] Verify: pages load, text shows.

### Task 2: Projects and Lab content
- [ ] `site/data/projects.json`: order Prompt Studio, Job Application Intelligence, GraphOps, StoryNest, PeopleFlow; status only Live / Prototype / In progress; optional `details: string[]` (max 3 short bullets).
- [ ] `site/data/lab.json`: Knowledge Graph Lab moves here; drop "Graph Retrieval Experiment" (planned only).
- [ ] `site/assets/site.js`: render `details` as `<ul class="project-details">` when present; CSS for it in `site/assets/site.css`.
- [ ] `python3 update_catalog.py`; verify projects page renders, no console errors.

### Task 3: Blog and small fixes
- [ ] Retitle posts ("How I write prompts I can test", "Scoring product ideas with n8n and an LLM") in posts.json and article `<title>`/h1; remove the "not X, it's Y" sentences named in the review.
- [ ] Remove duplicated `<!doctype html><html lang="en">` in 4 pages.
- [ ] Verify in browser (desktop + mobile), then commit.

Not in scope (needs the owner): Impressum postal address, privacy host details, CV PDF, LinkedIn URL, WBS course status.
