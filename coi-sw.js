/* Service worker for the analysis page.
   Pikafish runs in WebAssembly with several threads, which needs SharedArrayBuffer, which browsers
   only allow on a "cross-origin isolated" page (headers COOP: same-origin and COEP: require-corp).
   GitHub Pages cannot send custom headers, so this worker adds them to the analysis page and the
   engine files. Other pages of the site pass through untouched. Nothing is cached here. */
const ISOLATE = p => /\/phan-tich(\.html)?$/.test(p) || p.includes('/engine/');

self.addEventListener('install', () => self.skipWaiting());
self.addEventListener('activate', e => e.waitUntil(self.clients.claim()));

self.addEventListener('fetch', e => {
  const r = e.request;
  if (r.method !== 'GET' || (r.cache === 'only-if-cached' && r.mode !== 'same-origin')) return;
  const url = new URL(r.url);
  if (url.origin !== self.location.origin || !ISOLATE(url.pathname)) return;
  e.respondWith(fetch(r).then(res => {
    if (res.status === 0 || res.type === 'opaqueredirect') return res;
    const h = new Headers(res.headers);
    h.set('Cross-Origin-Opener-Policy', 'same-origin');
    h.set('Cross-Origin-Embedder-Policy', 'require-corp');
    h.set('Cross-Origin-Resource-Policy', 'same-origin');
    return new Response(res.body, { status: res.status, statusText: res.statusText, headers: h });
  }));
});
