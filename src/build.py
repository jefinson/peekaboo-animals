"""Builds the Peekaboo Animals game (6 levels + home screen) into one self-contained index.html plus PWA files.
Usage: python3 build.py <art_dir> <sounds_dir> <extra_voice_dir> <out_dir> [single_file_html]
"""
import base64, hashlib, json, os, re, sys

art, snd, extra, out = sys.argv[1:5]
os.makedirs(out, exist_ok=True)
here = os.path.dirname(os.path.abspath(__file__))
tpl = open(os.path.join(here, "template.html"), encoding="utf-8").read()

# keep in step with LEVELS in template.html
LEVELS = {
    "house": ["dog", "cat", "cow", "duck", "sheep", "pig", "horse", "chicken", "lion", "elephant"],
    "garden": ["dog", "cat", "bunny", "bird", "frog", "squirrel", "mouse", "hedgehog", "ladybug", "duck"],
    "farm": ["cow", "pig", "horse", "sheep", "goat", "donkey", "rooster", "turkey", "goose", "chick"],
    "sea": ["fish", "octopus", "crab", "turtle", "dolphin", "whale", "seal", "starfish", "seahorse", "otter"],
    "snow": ["penguin", "polarbear", "walrus", "fox", "reindeer", "puffin", "moose", "owl", "bunny", "dog"],
    "jungle": ["monkey", "parrot", "toucan", "giraffe", "zebra", "hippo", "panda", "koala", "sloth", "elephant"],
}
ANIMALS = list(dict.fromkeys(a for l in LEVELS.values() for a in l))
SFX = ["door_knock", "lock_click", "door_creak", "reveal_chime", "rustle", "leaves", "pop_cartoon", "chest_rattle",
       "chest_open", "bubbles", "jingle", "ice_pop", "boing", "slide_up"]
VOICE = ["say_knock", "say_goodnight", "say_who_bush", "say_who_barn", "say_who_chest", "say_who_igloo", "say_who_tree"] + \
        [f"lvl_{l}" for l in LEVELS]
MUSIC = ["music", "music_garden", "music_farm", "music_sea", "music_snow", "music_jungle"]


def clean(svg):
    svg = re.sub(r"<metadata>.*?</metadata>", "", svg, flags=re.S)
    svg = re.sub(r"<!--.*?-->", "", svg, flags=re.S)
    svg = re.sub(r"<\?xml.*?\?>", "", svg)
    svg = svg.replace(' xmlns:c2pa="http://c2pa.org/manifest"', "")
    svg = re.sub(r"<svg[^>]*>", lambda m: re.sub(r'\s(width|height)="\d+"', "", m.group(0)), svg, count=1)  # let CSS size it
    return re.sub(r"\n\s*\n", "\n", svg).strip()


def inner(svg):
    return re.sub(r"^<svg[^>]*>|</svg>$", "", clean(svg).strip()).strip()


def read(name):
    return open(f"{art}/{name}.svg").read()


house = clean(read("door")).replace("<svg ", '<svg class="house" aria-hidden="true" ', 1)

panel_raw = read("door-panel")
m = re.search(r'<!-- padlock -->\s*(<g transform="translate\(224 246\)">.*?</g>)', panel_raw, re.S)
assert m, "padlock group not found"
lock_inner = re.sub(r'transform="translate\(224 246\)"', "", m.group(1))
panel = panel_raw.replace(m.group(0), "")
panel = clean(panel).replace('fill="#4fb3ff"', 'style="fill:var(--door)"').replace('stroke="#2f8fdd"', 'style="stroke:var(--door-dark)"')
panel = panel.replace("<svg ", '<svg aria-hidden="true" ', 1)
lock = ('<svg viewBox="-28 -34 56 76" aria-hidden="true"><g stroke="#3b2a20" stroke-width="7" '
        'stroke-linejoin="round" stroke-linecap="round">' + lock_inner + "</g></svg>")
hint = ('<div class="hint" id="hint"><svg viewBox="0 0 100 100" aria-hidden="true"><circle cx="50" cy="50" r="44" fill="#fff8" stroke="#fff" stroke-width="5"/>'
        '<path d="M44 74 V40 a6 6 0 0 1 12 0 V58 l12 3 a7 7 0 0 1 5 8 L70 82 H46 Z" fill="#fff" stroke="#3b2a20" stroke-width="4" stroke-linejoin="round"/></svg></div>')


def scene(m):
    name, cls = m.group(1), m.group(2)
    s = clean(read("scene-" + name))
    attrs = f'class="{cls}" aria-hidden="true" ' if cls else 'aria-hidden="true" '
    return s.replace("<svg ", "<svg " + attrs, 1)


tpls = []
for a in ANIMALS:
    s = clean(read(a)).replace("<svg ", '<svg aria-hidden="true" ', 1)
    tpls.append(f'<template id="tpl-{a}">{s}</template>')

bgs = [f'<template id="bg-{l}">' + clean(read("scene-bg-" + l)).replace("<svg ", '<svg preserveAspectRatio="xMidYMax slice" aria-hidden="true" ', 1) + "</template>"
       for l in LEVELS if l != "house"]


# home screen cards: the hiding place with its mascot peeking out (600x700 stage coordinates)
def put(name, x, y, w, h, extra=""):
    s = clean(read(name))
    vb = re.search(r'viewBox="([^"]+)"', s).group(1)
    return f'<svg x="{x}" y="{y}" width="{w}" height="{h}" viewBox="{vb}" overflow="visible"{extra}>{inner(read(name))}</svg>'


def ground(col, edge):
    return f'<rect x="-200" y="640" width="1000" height="300" fill="{col}"/><rect x="-200" y="636" width="1000" height="8" fill="{edge}"/>'


CARDS = {
    "house": ("#bfe8ff", ground("#7ed957", "#5cbf3d") + put("door", 0, 0, 600, 700) + put("dog", 175, 410, 250, 250)),
    "garden": ("#d7f5c8", ground("#7ed957", "#5cbf3d") + put("bunny", 165, 150, 270, 270) + put("scene-bush", 0, 0, 600, 700)),
    "farm": ("#fff1c2", ground("#9bd462", "#7cbd45") + put("scene-barn", 0, 0, 600, 700) + put("goat", 175, 410, 250, 250)),
    "sea": ("#7fd0f7", ground("#f4d58d", "#e0b960") + put("scene-chest-back", 0, 0, 600, 700) + put("octopus", 165, 240, 270, 270)
            + put("scene-chest-front", 0, 0, 600, 700) + f'<g transform="rotate(-40 85 458)">{inner(read("scene-chest-lid"))}</g>'),
    "snow": ("#dff1ff", ground("#f7fcff", "#cfe6f5") + put("scene-igloo", 0, 0, 600, 700) + put("penguin", 175, 410, 250, 250)),
    "jungle": ("#c9f0d2", ground("#4caf50", "#3a9440") + put("scene-tree", 0, 0, 600, 700) + put("monkey", 175, 410, 250, 250)),
}
cards = [f'<template id="card-{k}"><svg data-bg="{bg}" viewBox="-60 -10 720 720" preserveAspectRatio="xMidYMid meet" aria-hidden="true">{body}</svg></template>'
         for k, (bg, body) in CARDS.items()]


def b64(path):
    return base64.b64encode(open(path, "rb").read()).decode()


sounds = {}
for n in ANIMALS + [f"say_{a}" for a in ANIMALS] + SFX + MUSIC + VOICE:
    p = next((f"{d}/{n}.mp3" for d in (snd, extra) if os.path.exists(f"{d}/{n}.mp3")), None)
    assert p, f"missing sound {n}"
    sounds[n] = b64(p)

pwa = ('<link rel="manifest" href="manifest.webmanifest">\n'
       '<link rel="apple-touch-icon" href="icon-180.png">\n'
       '<link rel="icon" type="image/png" href="icon-192.png">')

html = tpl.replace("<!--HOUSE_SVG-->", house).replace("<!--PANEL_SVG-->", panel).replace("<!--LOCK_SVG-->", lock)
html = html.replace("<!--HINT-->", hint)
html = re.sub(r"<!--SCENE:([a-z-]+)(?::([a-z-]+))?-->", scene, html)
html = (html.replace("<!--ANIMAL_TEMPLATES-->", "\n".join(tpls))
            .replace("<!--BG_TEMPLATES-->", "\n".join(bgs))
            .replace("<!--HOME_CARDS-->", "\n".join(cards))
            .replace("/*SOUNDS_JSON*/{}", json.dumps(sounds)))
assert "<!--SCENE" not in html and "<!--HINT" not in html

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
dog_inner = inner(read("dog"))
icon = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512" width="512" height="512">
<rect width="512" height="512" fill="#bfe8ff"/>
<rect x="0" y="420" width="512" height="92" fill="#7ed957"/>
<path d="M96 470 V250 A160 160 0 0 1 416 250 V470 Z" fill="#2e1f17" stroke="#3b2a20" stroke-width="10"/>
<g transform="translate(76 110) scale(0.9)">{dog_inner}</g>
</svg>"""
open(os.path.join(out, "icon.svg"), "w").write(icon)
print("index.html", round(os.path.getsize(f"{out}/index.html") / 1024), "KB;", len(sounds), "sounds;", len(ANIMALS), "animals")
