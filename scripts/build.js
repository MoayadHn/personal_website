#!/usr/bin/env node
// Build step for Cloudflare Workers Builds.
// Fills the postal address placeholder from the POSTAL_ADDRESS build variable,
// so the real address is never committed to git. Only the deployed copy changes.
// Without the variable (or on branches that have no token) the pages are left as they are.
const fs = require('fs');
const path = require('path');

const ROOT = path.join(__dirname, '..');
const TOKEN = '{{POSTAL_ADDRESS}}';
const FALLBACK = '[Postal address: TO BE COMPLETED BEFORE PUBLICATION]';
const FILES = ['site/impressum/index.html', 'site/privacy/index.html'];

const escapeHtml = s => s.replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;').replace(/"/g, '&quot;');
const raw = (process.env.POSTAL_ADDRESS || '').replace(/\s*\n\s*/g, ', ').trim();

if (raw.length > 200) {
  console.error('POSTAL_ADDRESS is longer than 200 characters; not applied.');
  process.exit(1);
}
const value = raw ? escapeHtml(raw) : FALLBACK;
if (!raw) console.warn('POSTAL_ADDRESS is not set: the Impressum and privacy pages keep the TO BE COMPLETED text.');

for (const rel of FILES) {
  const file = path.join(ROOT, rel);
  if (!fs.existsSync(file)) continue;
  const html = fs.readFileSync(file, 'utf8');
  if (!html.includes(TOKEN)) continue;
  fs.writeFileSync(file, html.split(TOKEN).join(value), 'utf8');
  console.log(`Filled postal address in ${rel}`);
}
