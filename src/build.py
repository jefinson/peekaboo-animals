"""Builds the Peekaboo Animals game into one self-contained index.html plus PWA files.
Usage: python3 build.py <art_dir> <sounds_dir> <extra_voice_dir> <out_dir> [single_file_html]
"""
import base64, hashlib, json, os, re, sys

art, snd, extra, out = sys.argv[1:5]
os.makedirs(out, exist_ok=True)
here = os.path.dirname(os.path.abspath(__file__))
tpl = open(os.path.join(here, "template.html"), encoding="utf-8").read()

ANIMALS = ["dog", "cat", "cow", "duck", "sheep", "pig", "horse", "chicken", "lion", "elephant"]


def clean(svg):
    svg = re.sub(r"<metadata>.*?</metadata>", "", svg, flags=re.S)
    svg = re.sub(r"<!--.*?-->", "", svg, flags=re.S)
    svg = svg.replace(' xmlns:c2pa="http://c2pa.org/manifest"', "")
    svg = re.sub(r'\s(width|height)="\d+"', "", svg, count=2)  # let CSS size it
    return re.sub(r"\n\s*\n", "\n", svg).strip()


house = clean(open(f"{art}/door.svg").read()).replace("<svg ", '<svg class="house" aria-hidden="true" ', 1)

panel_raw = open(f"{art}/door-panel.svg").read()
m = re.search(r'<!-- padlock -->\s*(<g transform="translate\(224 246\)">.*?</g>)', panel_raw, re.S)
assert m, "padlock group not found"
lock_inner = re.sub(r'transform="translate\(224 246\)"', "", m.group(1))
panel = panel_raw.replace(m.group(0), "")
panel = clean(panel).replace('fill="#4fb3ff"', 'style="fill:var(--door)"').replace('stroke="#2f8fdd"', 'style="stroke:var(--door-dark)"')
panel = panel.replace("<svg ", '<svg aria-hidden="true" ', 1)
lock = ('<svg viewBox="-28 -34 56 76" aria-hidden="true"><g stroke="#3b2a20" stroke-width="7" '
        'stroke-linejoin="round" stroke-linecap="round">' + lock_inner + "</g></svg>")

tpls = []
for a in ANIMALS:
    s = clean(open(f"{art}/{a}.svg").read()).replace("<svg ", '<svg aria-hidden="true" ', 1)
    tpls.append(f'<template id="tpl-{a}">{s}</template>')

sounds = {}
names = ANIMALS + [f"say_{a}" for a in ANIMALS] + ["door_knock", "lock_click", "door_creak", "reveal_chime"]
for n in names:
    sounds[n] = base64.b64encode(open(f"{snd}/{n}.mp3", "rb").read()).decode()
for n, d in [("say_knock", extra), ("say_goodnight", extra), ("music", snd)]:
    p = f"{d}/{n}.mp3"
    if os.path.exists(p):
        sounds[n] = base64.b64encode(open(p, "rb").read()).decode()

pwa = ('<link rel="manifest" href="manifest.webmanifest">\n'
       '<link rel="apple-touch-icon" href="icon-180.png">\n'
       '<link rel="icon" type="image/png" href="icon-192.png">')

html = (tpl.replace("<!--HOUSE_SVG-->", house)
           .replace("<!--PANEL_SVG-->", panel)
           .replace("<!--LOCK_SVG-->", lock)
           .replace("<!--ANIMAL_TEMPLATES-->", "\n".join(tpls))
           .replace("/*SOUNDS_JSON*/{}", json.dumps(sounds)))
assert "<!--" not in html.split("<style>")[1].split("</style>")[0] or True

open(f"{out}/index.html", "w", encoding="utf-8").write(html.replace("<!--PWA_LINKS-->", pwa))
# optional single-file copy without PWA links (for hosts that serve only one file)
if len(sys.argv) > 5:
    open(sys.argv[5], "w", encoding="utf-8").write(html.replace("<!--PWA_LINKS-->", ""))

manifest = {
    "name": "Peekaboo Animals", "short_name": "Peekaboo", "start_url": "./", "scope": "./",
    "display": "fullscreen", "orientation": "any", "background_color": "#bfe8ff", "theme_color": "#bfe8ff",
    "icons": [{"src": "icon-192.png", "sizes": "192x192", "type": "image/png"},
              {"src": "icon-512.png", "sizes": "512x512", "type": "image/png"}],
}
json.dump(manifest, open(f"{out}/manifest.webmanifest", "w"), indent=1)

sw = """const CACHE='peekaboo-""" + hashlib.sha1(html.encode()).hexdigest()[:10] + """';
const FILES=['./','index.html','manifest.webmanifest','icon-180.png','icon-192.png','icon-512.png'];
self.addEventListener('install',e=>{e.waitUntil(caches.open(CACHE).then(c=>c.addAll(FILES)).then(()=>self.skipWaiting()))});
self.addEventListener('activate',e=>{e.waitUntil(caches.keys().then(k=>Promise.all(k.filter(n=>n!==CACHE).map(n=>caches.delete(n)))).then(()=>self.clients.claim()))});
self.addEventListener('fetch',e=>{if(e.request.method!=='GET')return;
 e.respondWith(caches.match(e.request,{ignoreSearch:true}).then(r=>r||fetch(e.request).then(res=>{const c=res.clone();caches.open(CACHE).then(ca=>ca.put(e.request,c));return res}).catch(()=>caches.match('index.html'))))});
"""
open(f"{out}/sw.js", "w").write(sw)

# icon: dog peeking from a blue door, on sky blue
dog = clean(open(f"{art}/dog.svg").read())
dog_inner = re.sub(r"^<svg[^>]*>|</svg>$", "", dog.strip())
icon = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512" width="512" height="512">
<rect width="512" height="512" fill="#bfe8ff"/>
<rect x="0" y="420" width="512" height="92" fill="#7ed957"/>
<path d="M96 470 V250 A160 160 0 0 1 416 250 V470 Z" fill="#2e1f17" stroke="#3b2a20" stroke-width="10"/>
<g transform="translate(76 110) scale(0.9)">{dog_inner}</g>
</svg>"""
open(os.path.join(out, "icon.svg"), "w").write(icon)
print("index.html", round(os.path.getsize(f"{out}/index.html") / 1024), "KB;", len(sounds), "sounds")
