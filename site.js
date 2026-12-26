/* Спільний сценарій платформи. Нічого не надсилає; у пам’яті браузера зберігає лише розмір шрифту й контраст. */
(function(){"use strict";
const d=document,R=d.documentElement,$=(s,e)=>(e||d).querySelector(s),$$=(s,e)=>[...(e||d).querySelectorAll(s)];
const mem={g(k){try{return localStorage.getItem(k)}catch(e){return null}},s(k,v){try{localStorage.setItem(k,v)}catch(e){}}};
[["bBig","big"],["bCon","con"]].forEach(([id,c])=>{const b=$("#"+id);if(!b)return;
  const set=v=>{R.classList.toggle(c,v);b.setAttribute("aria-pressed",v)};set(mem.g("dm-"+c)==="1");
  b.onclick=()=>{const v=!R.classList.contains(c);set(v);mem.s("dm-"+c,v?"1":"0")}});
/* пошук: регістр, апострофи, ґ/г, схожі латинські літери в ідентифікаторах, прості закінчення */
const LAT={"а":"a","в":"b","е":"e","і":"i","к":"k","м":"m","н":"h","о":"o","р":"p","с":"c","т":"t","х":"x","у":"y"};
const norm=s=>s.toLowerCase().replace(/[’'ʼ`"«»]/g,"").replace(/ґ/g,"г").replace(/ё/g,"е").replace(/[–—]/g,"-").trim();
const lat=s=>s.replace(/[а-яіїє]/g,c=>LAT[c]||c);
const END=/(ями|ами|ого|ому|ими|ість|ості|ією|ою|ею|ів|їв|ах|ях|ам|ям|ий|ій|ої|их|ки|ка|ку|ок|а|я|у|ю|и|і|ї|е|о|ь)$/;
const PHON={"т":"t","р":"r","с":"s","і":"i","м":"m","г":"g","п":"p","в":"w","о":"o","а":"a","д":"d","к":"q"},phon=s=>s.replace(/[а-яії]/g,c=>PHON[c]||c);
const stem=w=>{if(w.length<5||!/^[а-яіїє-]+$/.test(w))return w;const s=w.replace(END,"");return s.length>3?s:w.replace(/[аяуюиіїеоь]$/,"")};
/* звичні назви програм, які учні вводять у пошук */
const SYN={"excel":"таблиц","ексель":"таблиц","scratch":"скретч","пайтон":"python","питон":"python","штмл":"html","хтмл":"html","ai":"ші","powerpoint":"презентац","фотошоп":"photopea","qr":"qr"};
const idlike=w=>/^[a-zа-яії]{2,3}-?\d|^\d\.\d/i.test(w);
const cat=$("#cat");
if(cat){
  const q=$("#q"),k=$("#fk"),t=$("#ft"),a=$("#fa"),cards=$$(".card",cat),cnt=$("#cnt"),none=$("#none");
  const data=cards.map(c=>({c,k:c.dataset.k,t:c.dataset.t.split(" "),a:c.dataset.a.split(" "),q:norm(c.dataset.q),id:norm(c.dataset.id)}));
  const P=new URLSearchParams(location.search);
  if(P.get("q"))q.value=P.get("q");for(const[p,e]of[["klas",k],["typ",t],["tema",a]]){const v=P.get(p);if(v&&[...e.options].some(o=>o.value===v))e.value=v}
  const run=push=>{const ws=norm(q.value).split(/\s+/).filter(Boolean);let n=0;
    for(const x of data){const ok=(!k.value||x.k===k.value)&&(!t.value||x.t.includes(t.value))&&(!a.value||x.a.includes(a.value))&&
      ws.every(w=>x.q.includes(stem(w))||(SYN[w]&&x.q.includes(SYN[w]))||x.id.includes(w)||(idlike(w)&&(lat(x.id).includes(lat(w))||x.id.includes(phon(w)))));x.c.hidden=!ok;if(ok)n++}
    const m10=n%10,m100=n%100;cnt.textContent="Знайдено: "+n+" "+(m10===1&&m100!==11?"ресурс":m10>1&&m10<5&&(m100<12||m100>14)?"ресурси":"ресурсів");none.hidden=n>0;
    if(push){const p=new URLSearchParams();if(q.value.trim())p.set("q",q.value.trim());if(k.value)p.set("klas",k.value);if(t.value)p.set("typ",t.value);if(a.value)p.set("tema",a.value);
      try{history.replaceState(null,"",p.toString()?"?"+p:location.pathname)}catch(e){}}};
  q.addEventListener("input",()=>run(1));[k,t,a].forEach(e=>e.addEventListener("change",()=>run(1)));
  $("#flt").addEventListener("submit",e=>{e.preventDefault();run(1)});
  $$("[data-reset]").forEach(b=>b.onclick=()=>{q.value=k.value=t.value=a.value="";run(1);q.focus()});
  run(0);
}
$$(".cp").forEach(b=>b.onclick=async()=>{const el=$("#"+b.dataset.for),s=el.innerText;let ok=false;
  try{await navigator.clipboard.writeText(s);ok=true}catch(e){const r=d.createRange();r.selectNodeContents(el);const g=getSelection();g.removeAllRanges();g.addRange(r);try{ok=d.execCommand("copy")}catch(_){}}
  b.textContent=ok?"✓ Скопійовано":"Виділено — натисни Ctrl+C";setTimeout(()=>b.textContent="Копіювати промпт",2500)});
const kf=$("#keyf");
if(kf)kf.addEventListener("submit",e=>{e.preventDefault();const v=$("#keyi").value.trim().toUpperCase().replace(/[^А-ЯІЇЄҐ]/g,"");let h=2166136261;
  for(const ch of kf.dataset.s+v){h^=ch.codePointAt(0);h=Math.imul(h,16777619)>>>0}
  const m=$("#keym");if(!v){m.textContent="Введіть ключове слово з маршрутного листа.";return}
  m.textContent=String(h)===kf.dataset.h?"✓ Правильно! Квест пройдено. Тепер виконайте фінальне завдання.":"✗ Поки що ні. Перевірте літери станцій у маршрутному листі."});
/* робота без інтернету для опублікованого сайту */
const root=d.body.dataset.root||"",web=/^https?:$/.test(location.protocol),ob=$("#offb"),om=$("#offm");
if(web&&"serviceWorker"in navigator){navigator.serviceWorker.register(root+"sw.js").catch(()=>{});
  if(ob){$("#offw").hidden=false;ob.onclick=async()=>{ob.disabled=true;om.textContent="Готуюся…";
    try{const L=await(await fetch(root+"offline.json")).json(),c=await caches.open(L.cache);let i=0,bad=0;const q=L.files.slice();
      await Promise.all([0,1,2,3].map(async()=>{while(q.length){const f=q.shift();try{const r=await fetch(root+f,{cache:"reload"});if(!r.ok)throw 0;await c.put(new URL(root+f,location.href).href,r)}catch(e){bad++}i++;om.textContent="Збережено "+i+" з "+L.files.length}}));
      om.textContent=bad?"Не вдалося зберегти "+bad+" файлів. Перевірте з’єднання й спробуйте ще раз.":"✓ Готово: сторінки, тренажери, ігри й симулятори відкриватимуться без інтернету в цьому браузері."
    }catch(e){om.textContent="Не вдалося завантажити перелік файлів. Перевірте з’єднання."}ob.disabled=false}}
}else if(ob){$("#offl").hidden=false}
})();
