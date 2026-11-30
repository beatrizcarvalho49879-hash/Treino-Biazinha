# gera o app publicado em ../../ficha (index.html, manifest, sw.js, ícones)
import os, json
from PIL import Image, ImageDraw
HERE=os.path.dirname(os.path.abspath(__file__)); OUT=os.path.join(HERE,"..","..","ficha")
os.makedirs(OUT, exist_ok=True)
app=open(os.path.join(HERE,"app.html"),encoding="utf-8").read()
head='''<!doctype html>
<html lang="pt-BR"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<meta name="theme-color" content="#0d0c10">
<meta name="apple-mobile-web-app-capable" content="yes">
<meta name="mobile-web-app-capable" content="yes">
<meta name="apple-mobile-web-app-status-bar-style" content="black-translucent">
<meta name="apple-mobile-web-app-title" content="Ficha">
<link rel="manifest" href="manifest.json">
<link rel="apple-touch-icon" href="icon-180.png">
<style>:root{padding-top:env(safe-area-inset-top,0px);padding-bottom:env(safe-area-inset-bottom,0px)}[hidden]{display:none!important}</style>
'''
open(os.path.join(OUT,"index.html"),"w",encoding="utf-8").write(head+app.replace("<style>","</head><body>\n<style>",1)+"\n</body></html>\n")
json.dump({"name":"Ficha","short_name":"Ficha","start_url":"./","scope":"./","display":"standalone","background_color":"#0d0c10","theme_color":"#0d0c10","lang":"pt-BR",
  "icons":[{"src":"icon-192.png","sizes":"192x192","type":"image/png"},{"src":"icon-512.png","sizes":"512x512","type":"image/png"}]},open(os.path.join(OUT,"manifest.json"),"w"),ensure_ascii=False,indent=1)
open(os.path.join(OUT,"sw.js"),"w").write('''const C="ficha-v1";
const CORE=["./","index.html","manifest.json","icon-180.png","icon-192.png","icon-512.png"];
self.addEventListener("install",e=>{e.waitUntil(caches.open(C).then(c=>c.addAll(CORE)));self.skipWaiting()});
self.addEventListener("activate",e=>{e.waitUntil(caches.keys().then(k=>Promise.all(k.filter(x=>x.startsWith("ficha-")&&x!==C).map(x=>caches.delete(x)))));self.clients.claim()});
// páginas: versão nova quando há internet (sem cache do navegador), cópia guardada offline; o resto: cópia guardada primeiro
self.addEventListener("fetch",e=>{const r=e.request;if(r.method!=="GET")return;
  if(new URL(r.url).origin!==location.origin&&!/fonts\\.(googleapis|gstatic)\\.com/.test(r.url))return;
  const save=res=>{if(res&&(res.ok||res.type==="opaque")){const cp=res.clone();caches.open(C).then(c=>c.put(r,cp))}return res};
  if(r.mode==="navigate"){e.respondWith(fetch(r,{cache:"no-store"}).then(save).catch(()=>caches.match(r).then(h=>h||caches.match("index.html"))));return}
  e.respondWith(caches.match(r).then(hit=>{const net=fetch(r).then(save).catch(()=>hit);return hit||net}))});
''')
# ícone: bilhete de papel com fita laranja e um haltere (família dos outros apps)
N=1024; im=Image.new("RGB",(N,N),"#0d0c10"); d=ImageDraw.Draw(im)
d.rectangle([140,190,884,900],fill="#f0ece2")
tape=Image.new("RGBA",(340,76),(255,107,26,235)).rotate(-3,expand=True,resample=Image.BICUBIC); im.paste(tape,(342,130),tape)
INK="#121016"
d.rounded_rectangle([300,520,724,580],radius=12,fill=INK)                       # barra
for x0 in (250,692):                                                             # anilhas grandes
    d.rounded_rectangle([x0,400,x0+82,700],radius=18,fill=INK)
for x0 in (205,780):                                                             # anilhas pequenas
    d.rounded_rectangle([x0,450,x0+40,650],radius=12,fill="#ff6b1a")
d.rectangle([140,860,884,900],fill="#2ee6c8")
for s in (180,192,512): im.resize((s,s),Image.LANCZOS).save(os.path.join(OUT,f"icon-{s}.png"))
print("ok")
