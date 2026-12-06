import assert from 'node:assert/strict';
import worker, { fillAddress } from './index.js';

const page = '<address>X<br>{{IMPRESSUM_ADDRESS}}<br>Germany</address><p>A, {{IMPRESSUM_ADDRESS_INLINE}}, Germany.</p>';

// fills both forms, escapes HTML
assert.equal(fillAddress(page, 'Street 1| 12345 Town '),
  '<address>X<br>Street 1<br>12345 Town<br>Germany</address><p>A, Street 1, 12345 Town, Germany.</p>');
assert.match(fillAddress(page, '<b>x</b>|1'), /&lt;b&gt;x&lt;\/b&gt;/);
// missing variable leaves the page unchanged
assert.equal(fillAddress(page, undefined), page);
assert.equal(fillAddress(page, ' | '), page);

// fetch handler: only legal pages are rewritten
const assets = { fetch: async req => new Response(page, { headers: { 'content-type': 'text/html; charset=utf-8', 'content-length': '1' } }) };
const env = { ASSETS: assets, IMPRESSUM_ADDRESS: 'Street 1|12345 Town' };
const legal = await worker.fetch(new Request('https://x.dev/impressum/'), env);
assert.match(await legal.text(), /Street 1<br>12345 Town/);
assert.equal(legal.headers.get('content-length'), null);
const other = await worker.fetch(new Request('https://x.dev/about/'), env);
assert.equal(await other.text(), page);
console.log('worker tests passed');
