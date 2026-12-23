const C="sistema-v297";const F=["./","index.html","manifest.json","icon-180.png","icon-512.png","favicon.svg"];
self.addEventListener("install",e=>{e.waitUntil(caches.open(C).then(c=>c.addAll(F.map(u=>new Request(u,{cache:"reload"})))));self.skipWaiting()});
self.addEventListener("activate",e=>{e.waitUntil(caches.keys().then(k=>Promise.all(k.filter(x=>x!==C).map(x=>caches.delete(x)))));self.clients.claim()});
self.addEventListener("fetch",e=>{const q=e.request;if(q.method!=="GET")return;const same=new URL(q.url).origin===location.origin;
  const cached=()=>caches.match(q,{ignoreSearch:true}).then(m=>m||(q.mode==="navigate"||same?caches.match("index.html"):undefined));
  const net=(same?fetch(q.url,{cache:"no-cache",credentials:"same-origin"}):fetch(q)).then(r=>{if(r&&r.ok){const cp=r.clone();caches.open(C).then(c=>c.put(q,cp))}return r});
  if(!same){e.respondWith(net.catch(()=>cached()));return}
  if(q.cache==="no-store"||q.cache==="reload"||/[?&]u=/.test(q.url)){e.respondWith(net.catch(()=>cached()));return}
  e.respondWith(new Promise(res=>{let done=false;const go=r=>{if(!done&&r){done=true;res(r)}};
    const t=setTimeout(()=>cached().then(m=>m?go(m):null),2500);
    net.then(r=>{clearTimeout(t);go(r)}).catch(()=>{clearTimeout(t);cached().then(m=>go(m||Response.error()))});
    net.then(r=>{if(done)return;go(r)},()=>{})}))});
self.addEventListener("push",e=>{let d={};try{d=e.data?e.data.json():{}}catch(x){d={title:"Kairós",body:e.data?e.data.text():""}}
  e.waitUntil(self.registration.showNotification(d.title||"Kairós",{body:d.body||"",icon:"icon-180.png",badge:"icon-180.png",tag:d.tag||undefined,data:d.url||("./")}))});
self.addEventListener("notificationclick",e=>{e.notification.close();const q=String(e.notification.data||"");const u=/^\.\/\?open=noche-av/.test(q)?q:"./";e.waitUntil(clients.matchAll({type:"window",includeUncontrolled:true}).then(L=>{for(const c of L){if("focus"in c){c.postMessage({kairosOpen:u});return c.focus()}}return clients.openWindow(u)}))});
