// Runs at the top of pikafish.js. pikafish.js is started as a Web Worker by the page;
// Emscripten also loads it inside every pthread worker, where this block does nothing.
if (!Module['ENVIRONMENT_IS_PTHREAD']) {
  // Threads: one per spare core, at most 6. The pool holds one more worker because the
  // engine starts with 1 search thread before the page sets Threads once.
  var PF_THREADS = Math.max(1, Math.min(6, ((self.navigator && navigator.hardwareConcurrency) || 2) - 1));
  var PF_NET = 'pikafish.nnue', PF_CACHE = 'pikafish-net-v1';  // bump the names (here and PF_KEY) with a new network file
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
  // The network file (48 MB) is downloaded once and kept in the browser. It is kept with the Cache API;
  // if that is missing or refuses the file (seen on some Safari setups), in IndexedDB instead. Reading
  // tries both. The page is told where the copy went, or why none could be kept ('store' message), so a
  // browser that forgets the file shows a reason instead of silently downloading it every time.
  var PF_IDB = 'pikafish', PF_KEY = 'pikafish.nnue@v1';
  var pfErr = function (e) { return e ? String(e.name || 'Error') + (e.message ? ': ' + e.message : '') : 'unknown'; };
  var pfIdb = function () {
    return new Promise(function (res) {
      try {
        var rq = indexedDB.open(PF_IDB, 1);
        rq.onupgradeneeded = function () { rq.result.createObjectStore('f'); };
        rq.onsuccess = function () { res(rq.result); };
        rq.onerror = rq.onblocked = function () { res(null); };
      } catch (e) { res(null); }
    });
  };
  var pfIdbGet = function (db) {
    return new Promise(function (res) {
      try {
        var rq = db.transaction('f', 'readonly').objectStore('f').get(PF_KEY);
        rq.onsuccess = function () { res(rq.result || null); };
        rq.onerror = function () { res(null); };
      } catch (e) { res(null); }
    });
  };
  var pfIdbPut = function (db, buf) {
    return new Promise(function (res, rej) {
      try {
        var tx = db.transaction('f', 'readwrite');
        tx.objectStore('f').put(buf, PF_KEY);
        tx.oncomplete = function () { res('idb'); };
        tx.onerror = tx.onabort = function () { rej(tx.error || new Error('IndexedDB')); };
      } catch (e) { rej(e); }
    });
  };
  var pfDownload = function (url) {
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
        return buf.buffer;
      });
    });
  };
  var pfLoadNet = function () {
    var url = new URL(PF_NET, self.location.href).href, cache = null, db = null;
    var fromStore = function (buf, where) {
      pfPost({ type: 'progress', loaded: 1, total: 1, cached: true });
      pfPost({ type: 'store', ok: true, where: where, hit: true });
      return buf;
    };
    return (self.caches ? caches.open(PF_CACHE).catch(function () { return null; }) : Promise.resolve(null))
      .then(function (c) { cache = c; return c ? c.match(url).catch(function () { return null; }) : null; })
      .then(function (hit) { return hit ? hit.arrayBuffer().catch(function () { return null; }) : null; })
      .then(function (buf) {
        if (buf && buf.byteLength > 1e6) return fromStore(buf, 'cache');
        return (self.indexedDB ? pfIdb() : Promise.resolve(null))
          .then(function (d) { db = d; return d ? pfIdbGet(d) : null; })
          .then(function (got) {
            if (got && got.byteLength > 1e6) return fromStore(got, 'idb');
            return pfDownload(url).then(function (buf) {
              var why = [];
              var viaCache = cache
                ? cache.put(url, new Response(buf.slice(0)))
                    .then(function () { return cache.match(url); })
                    .then(function (r) { if (!r) throw new Error('cache.put did not keep the file'); return 'cache'; })
                : Promise.reject(new Error('no Cache API in this worker'));
              viaCache
                .catch(function (e) { why.push('Cache API: ' + pfErr(e)); if (!db) throw new Error('no IndexedDB'); return pfIdbPut(db, buf.slice(0)); })
                .then(function (where) { pfPost({ type: 'store', ok: true, where: where }); },
                      function (e) { why.push('IndexedDB: ' + pfErr(e)); pfPost({ type: 'store', ok: false, msg: why.join('; ') }); });
              return buf;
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
