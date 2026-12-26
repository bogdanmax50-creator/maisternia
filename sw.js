/* Service worker: спершу мережа, без мережі — збережена копія. Версію підставляє генератор. */
const C="dm-39e3bb487aa2",SHELL=["index.html", "katalog.html", "dovidka.html", "style.css", "site.js", "img/robik.svg", "klas-5.html", "klas-6.html", "klas-7.html", "klas-8.html", "klas-9.html"];
self.addEventListener("install",e=>e.waitUntil(caches.open(C).then(c=>c.addAll(SHELL)).then(()=>self.skipWaiting())));
self.addEventListener("activate",e=>e.waitUntil(caches.keys().then(k=>Promise.all(k.filter(x=>x.startsWith("dm-")&&x!==C).map(x=>caches.delete(x)))).then(()=>self.clients.claim())));
self.addEventListener("fetch",e=>{const r=e.request;if(r.method!=="GET"||new URL(r.url).origin!==location.origin||r.headers.has("range"))return;
  e.respondWith(fetch(r).then(x=>{if(x.status===200){const y=x.clone();e.waitUntil(caches.open(C).then(c=>c.put(r.url.split(/[?#]/)[0],y)))}return x})
    .catch(async()=>{let u=r.url.split(/[?#]/)[0];if(u.endsWith("/"))u+="index.html";const c=await caches.open(C);const m=await c.match(u)||await c.match(u.replace(/index\.html$/,""));if(m)return m;
      if(r.mode==="navigate")return new Response('<!DOCTYPE html><html lang="uk"><meta charset="utf-8"><meta name="viewport" content="width=device-width"><title>Немає інтернету</title><body style="font:18px/1.5 Arial;margin:12vh 8vw"><h1>Немає інтернету</h1><p>Цю сторінку ще не збережено на пристрої. Поверніться назад або відкрийте її, коли з’явиться зв’язок.</p><p><a href="javascript:history.back()">← Назад</a></p>',{headers:{"Content-Type":"text/html; charset=utf-8"}});
      return Response.error()}))});
