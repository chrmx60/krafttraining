"""Builds the installable web app (PWA) in ./pwa from a source index.html next to this script.
Usage: python3 build_pwa.py   (needs Pillow for the icons)"""
import re, os, hashlib, json
from PIL import Image, ImageDraw
here=os.path.dirname(os.path.abspath(__file__)); out=os.path.join(here,'pwa'); os.makedirs(out,exist_ok=True)
src=open(os.path.join(here,'index.html'),encoding='utf-8').read()
src=re.sub(r'<meta name="claude:search"[^>]*>\n?','',src)
head_add='''<link rel="manifest" href="manifest.webmanifest">
<link rel="apple-touch-icon" href="icon-180.png">
<link rel="icon" type="image/png" href="icon-192.png">
<meta name="apple-mobile-web-app-title" content="Kraft">
<meta name="apple-mobile-web-app-status-bar-style" content="default">
<meta name="mobile-web-app-capable" content="yes">
'''
src=src.replace('</title>\n','</title>\n'+head_add,1)
body_add='''<script>
if('serviceWorker' in navigator){addEventListener('load',()=>navigator.serviceWorker.register('sw.js').catch(()=>{}))}
try{navigator.storage&&navigator.storage.persist&&navigator.storage.persist()}catch(e){}
</script>
'''
src=src.replace('</body>',body_add+'</body>',1)
open(os.path.join(out,'index.html'),'w',encoding='utf-8').write(src)
# icons: black square, white barbell
def icon(n,pad=0.0):
    s=n*4; im=Image.new('RGB',(s,s),'black'); d=ImageDraw.Draw(im)
    c=s/2; k=s*(1-2*pad)/1024
    def r(x0,y0,x1,y1,rad): d.rounded_rectangle([c+x0*k,c+y0*k,c+x1*k,c+y1*k],radius=rad*k,fill='white')
    r(-300,-22,300,22,22)                 # bar
    r(-250,-170,-190,170,30); r(190,-170,250,170,30)   # big plates
    r(-330,-110,-275,110,26); r(275,-110,330,110,26)   # small plates
    return im.resize((n,n),Image.LANCZOS)
for n in (180,192,512): icon(n).save(os.path.join(out,f'icon-{n}.png'))
icon(512,0.1).save(os.path.join(out,'icon-maskable-512.png'))
manifest={"name":"Krafttraining","short_name":"Kraft","start_url":"./","scope":"./","display":"standalone","background_color":"#ffffff","theme_color":"#ffffff","lang":"de",
 "icons":[{"src":"icon-192.png","sizes":"192x192","type":"image/png"},{"src":"icon-512.png","sizes":"512x512","type":"image/png"},{"src":"icon-maskable-512.png","sizes":"512x512","type":"image/png","purpose":"maskable"}]}
open(os.path.join(out,'manifest.webmanifest'),'w').write(json.dumps(manifest,ensure_ascii=False,indent=1))
ver=hashlib.sha1(src.encode()).hexdigest()[:10]
sw=f'''const C='kraft-{ver}';
const FILES=['./','index.html','manifest.webmanifest','icon-180.png','icon-192.png','icon-512.png'];
self.addEventListener('install',e=>{{e.waitUntil(caches.open(C).then(c=>c.addAll(FILES)).then(()=>self.skipWaiting()))}});
self.addEventListener('activate',e=>{{e.waitUntil(caches.keys().then(k=>Promise.all(k.filter(x=>x!==C).map(x=>caches.delete(x)))).then(()=>self.clients.claim()))}});
self.addEventListener('fetch',e=>{{
  const u=new URL(e.request.url);
  if(e.request.method!=='GET')return;
  if(u.origin!==location.origin){{e.respondWith(caches.open(C).then(c=>c.match(e.request).then(r=>r||fetch(e.request).then(n=>{{if(n.ok||n.type==='opaque')c.put(e.request,n.clone());return n}}))));return}}
  /* network first, but after 2.5 s fall back to the cache so a weak gym signal never blocks the start */
  e.respondWith(new Promise(res=>{{
    let done=false;const fin=r=>{{if(!done&&r){{done=true;res(r)}}}};
    const fromCache=()=>caches.match(e.request).then(r=>r||(e.request.mode==='navigate'?caches.match('index.html'):undefined));
    const tm=setTimeout(()=>fromCache().then(fin),2500);
    fetch(e.request).then(n=>{{clearTimeout(tm);if(n.ok){{const cp=n.clone();caches.open(C).then(c=>c.put(e.request,cp))}}fin(n)}})
      .catch(()=>{{clearTimeout(tm);fromCache().then(r=>{{if(r)fin(r);else if(!done){{done=true;res(Response.error())}}}})}});
  }}));
}});
'''
open(os.path.join(out,'sw.js'),'w').write(sw)
open(os.path.join(out,'.nojekyll'),'w').write('')
print('ok',ver)
