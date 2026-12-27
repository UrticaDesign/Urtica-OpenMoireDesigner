/* Lar siden åpnes uten nett når den ligger på GitHub Pages.
   Med nett brukes alltid siste versjon. Uten nett vises frakoblet-filen fra mellomlageret. */
const LAGER='omd-uten-nett', FIL='uten-nett/Urtica-OpenMoireDesigner-uten-nett.html';
const hent=async()=>{ const r=await fetch(FIL,{cache:'no-cache'}); if (!r.ok) throw new Error(r.status); await (await caches.open(LAGER)).put(FIL,r); };
self.addEventListener('install', e=>{ self.skipWaiting(); e.waitUntil(hent()); });
self.addEventListener('activate', e=>e.waitUntil(self.clients.claim()));
self.addEventListener('fetch', e=>{
  if (e.request.mode!=='navigate') return;
  const u=new URL(e.request.url), rot=new URL('./',self.registration.scope).pathname;
  if (u.pathname!==rot && u.pathname!==rot+'index.html') return;
  e.respondWith((async()=>{
    const lagret=await (await caches.open(LAGER)).match(FIL);
    if (!lagret) return fetch(e.request);
    try {
      const r=await Promise.race([fetch(e.request), new Promise((_,nei)=>setTimeout(nei,5000))]);
      if (!r.ok) return lagret;
      e.waitUntil(hent().catch(()=>{}));
      return r;
    } catch(err){ return lagret; }
  })());
});
