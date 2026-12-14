const C='kraft-e7f62eba49';
const FILES=['./','index.html','manifest.webmanifest','icon-180.png','icon-192.png','icon-512.png'];
self.addEventListener('install',e=>{e.waitUntil(caches.open(C).then(c=>c.addAll(FILES)).then(()=>self.skipWaiting()))});
self.addEventListener('activate',e=>{e.waitUntil(caches.keys().then(k=>Promise.all(k.filter(x=>x!==C).map(x=>caches.delete(x)))).then(()=>self.clients.claim()))});
self.addEventListener('fetch',e=>{
  const u=new URL(e.request.url);
  if(e.request.method!=='GET')return;
  if(u.origin!==location.origin){e.respondWith(caches.open(C).then(c=>c.match(e.request).then(r=>r||fetch(e.request).then(n=>{if(n.ok||n.type==='opaque')c.put(e.request,n.clone());return n}))));return}
  /* network first, but after 2.5 s fall back to the cache so a weak gym signal never blocks the start */
  e.respondWith(new Promise(res=>{
    let done=false;const fin=r=>{if(!done&&r){done=true;res(r)}};
    const fromCache=()=>caches.match(e.request).then(r=>r||(e.request.mode==='navigate'?caches.match('index.html'):undefined));
    const tm=setTimeout(()=>fromCache().then(fin),2500);
    fetch(e.request).then(n=>{clearTimeout(tm);if(n.ok){const cp=n.clone();caches.open(C).then(c=>c.put(e.request,cp))}fin(n)})
      .catch(()=>{clearTimeout(tm);fromCache().then(r=>{if(r)fin(r);else if(!done){done=true;res(Response.error())}})});
  }));
});
