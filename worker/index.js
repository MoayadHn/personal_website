// Serves the static site from ./site and fills in the postal address on the
// legal pages at request time, so the address never has to be stored in Git.
// Set IMPRESSUM_ADDRESS in Cloudflare (Settings → Variables and Secrets),
// lines separated by "|", e.g. "Street 1|12345 City".

const PAGES = ['/impressum/', '/privacy/'];

const escapeHtml = value => String(value).replace(/[&<>"']/g, c => ({
  '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;'
}[c]));

export function fillAddress(html, rawAddress) {
  const lines = String(rawAddress || '').split('|').map(s => s.trim()).filter(Boolean);
  if (!lines.length) return html;
  const safe = lines.map(escapeHtml);
  return html
    .replaceAll('{{IMPRESSUM_ADDRESS}}', safe.join('<br>'))
    .replaceAll('{{IMPRESSUM_ADDRESS_INLINE}}', safe.join(', '));
}

export default {
  async fetch(request, env) {
    const response = await env.ASSETS.fetch(request);
    const { pathname } = new URL(request.url);
    const type = response.headers.get('content-type') || '';
    if (!PAGES.includes(pathname) || !response.ok || !type.includes('text/html')) return response;
    if (!env.IMPRESSUM_ADDRESS) console.warn('IMPRESSUM_ADDRESS is not set; legal pages show a placeholder.');
    const html = fillAddress(await response.text(), env.IMPRESSUM_ADDRESS);
    const headers = new Headers(response.headers);
    headers.delete('content-length');
    headers.delete('etag');
    headers.set('cache-control', 'no-cache');
    return new Response(html, { status: response.status, headers });
  }
};
