// Runs at the top of pikafish.js. pikafish.js is started as a Web Worker by the page;
// Emscripten also loads it inside every pthread worker, where this block does nothing.
if (!Module['ENVIRONMENT_IS_PTHREAD']) {
  // Threads: one per spare core, at most 6. The pool holds one more worker because the
  // engine starts with 1 search thread before the page sets Threads once.
  var PF_THREADS = Math.max(1, Math.min(6, ((self.navigator && navigator.hardwareConcurrency) || 2) - 1));
  var PF_NET = 'pikafish.nnue', PF_CACHE = 'pikafish-net-v1';
  var pfReady = false, pfQueue = [];
  var pfPost = function (m) { postMessage(m); };
  var pfRun = function (c) { ccall('uci_command', null, ['string'], [c]); };
  Module['print'] = Module['printErr'] = function (t) { pfPost({ type: 'line', line: String(t) }); };
  Module['onLine'] = function (t) { pfPost({ type: 'line', line: t }); };
  Module['onAbort'] = function (w) { pfPost({ type: 'error', msg: String(w) }); };
  Module['onEngineReady'] = function () {
    try { FS.unlink('/' + PF_NET); } catch (e) {}  // the net is in engine memory now
    pfReady = true;
    pfPost({ type: 'ready', threads: PF_THREADS });
    pfQueue.splice(0).forEach(pfRun);
  };
  self.onmessage = function (e) {
    if (typeof e.data !== 'string') return;
    if (pfReady) pfRun(e.data); else pfQueue.push(e.data);
  };
  var pfLoadNet = function () {
    var url = new URL(PF_NET, self.location.href).href;
    var open = self.caches ? caches.open(PF_CACHE).catch(function () { return null; }) : Promise.resolve(null);
    return open.then(function (cache) {
      return (cache ? cache.match(url) : Promise.resolve(null)).then(function (hit) {
        if (hit) { pfPost({ type: 'progress', loaded: 1, total: 1, cached: true }); return hit.arrayBuffer(); }
        return fetch(url).then(function (res) {
          if (!res.ok) throw new Error('HTTP ' + res.status);
          var total = +res.headers.get('content-length') || 0, got = 0, parts = [], rd = res.body.getReader();
          var pump = function () {
            return rd.read().then(function (r) {
              if (r.done) return;
              parts.push(r.value); got += r.value.length;
              pfPost({ type: 'progress', loaded: got, total: Math.max(total, got) });
              return pump();
            });
          };
          return pump().then(function () {
            var buf = new Uint8Array(got), o = 0;
            parts.forEach(function (p) { buf.set(p, o); o += p.length; });
            if (cache) cache.put(url, new Response(buf.slice(0))).catch(function () {});
            return buf.buffer;
          });
        });
      });
    });
  };
  Module['preRun'] = [function () {
    addRunDependency('pf-net');
    pfLoadNet().then(function (buf) {
      FS.writeFile('/' + PF_NET, new Uint8Array(buf));
      removeRunDependency('pf-net');
    }).catch(function (err) { pfPost({ type: 'error', msg: 'Không tải được file mạng của máy: ' + err }); });
  }];
}
