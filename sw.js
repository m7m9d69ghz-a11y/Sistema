const C="sistema-v118";const F=["./","index.html","manifest.json","icon-180.png","icon-512.png"];
self.addEventListener("install",e=>{e.waitUntil(caches.open(C).then(c=>c.addAll(F.map(u=>new Request(u,{cache:"reload"})))));self.skipWaiting()});
self.addEventListener("activate",e=>{e.waitUntil(caches.keys().then(k=>Promise.all(k.filter(x=>x!==C).map(x=>caches.delete(x)))));self.clients.claim()});
self.addEventListener("fetch",e=>{const q=e.request;if(q.method!=="GET")return;const same=new URL(q.url).origin===location.origin;
  const net=same?fetch(q.url,{cache:"no-cache",credentials:"same-origin"}):fetch(q);
  e.respondWith(net.then(r=>{if(r&&r.ok){const cp=r.clone();caches.open(C).then(c=>c.put(q,cp))}return r}).catch(()=>caches.match(q,{ignoreSearch:true}).then(m=>m||caches.match("index.html"))))});
