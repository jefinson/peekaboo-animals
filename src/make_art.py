"""Draws the Level 2-6 animals as 400x400 SVGs in the same style as the Level 1 art
(flat bright fills, #3b2a20 outline width 7, round eyes with a white highlight, pink cheeks,
a hidden <g class="wave-arm"> for the goodbye wave, pivot 262,292).
Usage: python3 make_art.py <out_dir>
"""
import os, sys

O = "#3b2a20"
PINK = "#ff9aa8"
CREAM = "#fff1dc"


def svg(body, arm, extra=""):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 400" width="400" height="400">\n'
            f'<g stroke="{O}" stroke-width="7" stroke-linejoin="round" stroke-linecap="round">\n{body}\n</g>\n{extra}\n'
            f'<g class="wave-arm" opacity="0" stroke="{O}" stroke-linecap="round" stroke-linejoin="round">\n{arm}\n</g>\n</svg>\n')


def arm(c):
    return (f'<path d="M262 292 Q300 270 318 222" fill="none" stroke-width="36"/>'
            f'<path d="M262 292 Q300 270 318 222" fill="none" stroke="{c}" stroke-width="22"/>'
            f'<circle cx="320" cy="214" r="22" fill="{c}" stroke-width="7"/>')


def wing_arm(c):
    return (f'<path d="M262 292 Q292 262 330 214 Q336 250 300 290 Z" fill="{c}" stroke-width="7"/>')


def eyes(x1, x2, y, r=15):
    return (f'<circle cx="{x1}" cy="{y}" r="{r}" fill="{O}"/><circle cx="{x2}" cy="{y}" r="{r}" fill="{O}"/>')


def shine(x1, x2, y, r=15):
    d = r * 0.34
    return (f'<g fill="#ffffff" stroke="none"><circle cx="{x1 + d}" cy="{y - d}" r="{r * 0.37:.1f}"/>'
            f'<circle cx="{x2 + d}" cy="{y - d}" r="{r * 0.37:.1f}"/></g>')


def cheeks(x1, x2, y, r=12):
    return f'<g fill="{PINK}" opacity="0.6" stroke="none"><circle cx="{x1}" cy="{y}" r="{r}"/><circle cx="{x2}" cy="{y}" r="{r}"/></g>'


def smile(cx, cy, w=16):
    return f'<path d="M{cx - w} {cy} Q{cx} {cy + w * 0.9} {cx + w} {cy}" fill="none" stroke-width="6"/>'


def wmouth(cx, cy, w=13):
    return (f'<path d="M{cx} {cy - 8} V{cy} Q{cx - w * 0.5} {cy + w} {cx - w} {cy + 2} '
            f'M{cx} {cy} Q{cx + w * 0.5} {cy + w} {cx + w} {cy + 2}" fill="none" stroke-width="6"/>')


def sitbody(c, belly, cy=300, rx=90, ry=78):
    return (f'<ellipse cx="200" cy="{cy}" rx="{rx}" ry="{ry}" fill="{c}"/>'
            f'<ellipse cx="200" cy="{cy + 15}" rx="{rx * 0.56:.0f}" ry="{ry * 0.7:.0f}" fill="{belly}"/>')


def paws(c, y=372, dx=40):
    return (f'<ellipse cx="{200 - dx}" cy="{y}" rx="30" ry="18" fill="{c}"/>'
            f'<ellipse cx="{200 + dx}" cy="{y}" rx="30" ry="18" fill="{c}"/>')


def feet(c, y=372):  # bird feet
    return (f'<path d="M160 {y - 12} l-18 18 M160 {y - 12} l0 22 M160 {y - 12} l18 18" fill="none" stroke="{c}" stroke-width="9"/>'
            f'<path d="M240 {y - 12} l-18 18 M240 {y - 12} l0 22 M240 {y - 12} l18 18" fill="none" stroke="{c}" stroke-width="9"/>')


def whiskers(cx, cy, w=60):
    return (f'<g stroke-width="4" fill="none"><path d="M{cx - 30} {cy} L{cx - w - 30} {cy - 8} M{cx - 30} {cy + 10} L{cx - w - 30} {cy + 16}"/>'
            f'<path d="M{cx + 30} {cy} L{cx + w + 30} {cy - 8} M{cx + 30} {cy + 10} L{cx + w + 30} {cy + 16}"/></g>')


A = {}

# ---------------- Garden ----------------
c, l = "#e8e2ee", "#ffffff"
A["bunny"] = svg(f"""
<circle cx="292" cy="338" r="26" fill="#ffffff"/>
{sitbody(c, l, 305, 86, 74)}{paws(l)}
<ellipse cx="160" cy="70" rx="26" ry="66" fill="{c}" transform="rotate(-12 160 70)"/>
<ellipse cx="240" cy="70" rx="26" ry="66" fill="{c}" transform="rotate(12 240 70)"/>
<ellipse cx="160" cy="74" rx="12" ry="46" fill="#ffb3c4" stroke="none" transform="rotate(-12 160 74)"/>
<ellipse cx="240" cy="74" rx="12" ry="46" fill="#ffb3c4" stroke="none" transform="rotate(12 240 74)"/>
<circle cx="200" cy="175" r="82" fill="{c}"/>
<ellipse cx="200" cy="208" rx="44" ry="32" fill="#ffffff"/>
<rect x="190" y="222" width="20" height="18" rx="4" fill="#ffffff" stroke-width="5"/>
{wmouth(200, 216, 14)}
<path d="M188 196 Q200 190 212 196 Q206 208 200 208 Q194 208 188 196 Z" fill="#ff7a9a" stroke-width="5"/>
{eyes(165, 235, 160)}
{whiskers(200, 210, 40)}
""", arm(c), shine(165, 235, 160) + cheeks(140, 260, 200))

c = "#6cc3ff"
A["bird"] = svg(f"""
<path d="M300 250 Q355 250 368 300 Q330 300 300 290 Z" fill="#3f9ee0"/>
<path d="M200 70 Q190 40 206 34 M200 70 Q214 44 230 48" fill="none" stroke-width="7"/>
<ellipse cx="200" cy="225" rx="128" ry="135" fill="{c}"/>
<ellipse cx="200" cy="275" rx="82" ry="80" fill="#ffb25b"/>
<path d="M86 230 Q60 280 110 320 Q120 280 120 240 Z" fill="#3f9ee0"/>
<path d="M314 230 Q340 280 290 320 Q280 280 280 240 Z" fill="#3f9ee0"/>
<path d="M180 192 L220 192 L200 222 Z" fill="#ffd23f"/>
{eyes(160, 240, 165)}
{feet("#ff9f43", 372)}
""", wing_arm("#3f9ee0"), shine(160, 240, 165) + cheeks(130, 270, 200))

c = "#7ed36b"
A["frog"] = svg(f"""
{sitbody(c, "#d9f5b5", 305, 92, 72)}{paws(c, 372, 52)}
<ellipse cx="200" cy="195" rx="118" ry="80" fill="{c}"/>
<circle cx="140" cy="125" r="42" fill="{c}"/><circle cx="260" cy="125" r="42" fill="{c}"/>
<circle cx="140" cy="122" r="27" fill="#ffffff" stroke-width="5"/><circle cx="260" cy="122" r="27" fill="#ffffff" stroke-width="5"/>
<circle cx="144" cy="126" r="15" fill="{O}"/><circle cx="256" cy="126" r="15" fill="{O}"/>
<path d="M130 215 Q200 268 270 215" fill="none" stroke-width="7"/>
<circle cx="185" cy="180" r="4" fill="{O}"/><circle cx="215" cy="180" r="4" fill="{O}"/>
""", arm(c), shine(144, 256, 126) + cheeks(115, 285, 215, 15))

c = "#d4813f"
A["squirrel"] = svg(f"""
<path d="M260 360 Q360 360 350 240 Q345 150 285 120 Q245 105 250 150 Q300 160 300 240 Q300 300 240 330 Z" fill="{c}"/>
<path d="M298 230 Q300 180 270 150" fill="none" stroke="#f0b07a" stroke-width="14"/>
{sitbody(c, "#fbe3c4", 305, 82, 74)}{paws("#fbe3c4")}
<path d="M135 115 L128 60 L170 100 Z" fill="{c}"/><path d="M265 115 L272 60 L230 100 Z" fill="{c}"/>
<circle cx="200" cy="170" r="80" fill="{c}"/>
<ellipse cx="200" cy="208" rx="48" ry="34" fill="#fbe3c4"/>
<ellipse cx="200" cy="196" rx="13" ry="9" fill="{O}"/>
{wmouth(200, 212, 14)}
{eyes(165, 235, 158)}
<g transform="translate(200 300)"><ellipse cx="0" cy="8" rx="26" ry="28" fill="#c58a4e"/><path d="M-30 -8 Q0 -30 30 -8 Q0 4 -30 -8 Z" fill="#8a5a33"/></g>
""", arm(c), shine(165, 235, 158) + cheeks(138, 262, 198))

c = "#bdb6cc"
A["mouse"] = svg(f"""
<path d="M280 350 Q350 360 340 300 Q330 260 360 240" fill="none" stroke="#ff9fb8" stroke-width="10"/>
{sitbody(c, "#f4f0fa", 305, 84, 72)}{paws("#f4f0fa")}
<circle cx="120" cy="105" r="52" fill="{c}"/><circle cx="280" cy="105" r="52" fill="{c}"/>
<circle cx="120" cy="105" r="32" fill="#ffb3c4" stroke="none"/><circle cx="280" cy="105" r="32" fill="#ffb3c4" stroke="none"/>
<ellipse cx="200" cy="180" rx="80" ry="76" fill="{c}"/>
<ellipse cx="200" cy="212" rx="40" ry="28" fill="#f4f0fa"/>
<circle cx="200" cy="200" r="12" fill="#ff7a9a"/>
{wmouth(200, 218, 12)}
{eyes(168, 232, 168, 14)}
{whiskers(200, 208, 50)}
""", arm(c), shine(168, 232, 168, 14) + cheeks(142, 258, 205))

c = "#f3d6ac"
spikes = " ".join(f"{200 + r * __import__('math').cos(a):.0f},{215 + r * __import__('math').sin(a) * 0.92:.0f}"
                  for i in range(26) for a, r in [((i / 26) * 6.283 + 3.14, 150 if i % 2 == 0 else 118)])
A["hedgehog"] = svg(f"""
<polygon points="{spikes}" fill="#8a5a33" transform="translate(0 20)"/>
{sitbody(c, "#fff4e2", 310, 80, 68)}{paws(c)}
<ellipse cx="200" cy="200" rx="88" ry="80" fill="{c}"/>
<ellipse cx="200" cy="225" rx="34" ry="24" fill="#fff4e2"/>
<circle cx="200" cy="214" r="13" fill="{O}"/>
{smile(200, 234, 14)}
{eyes(165, 235, 180, 14)}
""", arm(c), shine(165, 235, 180, 14) + cheeks(140, 260, 215))

A["ladybug"] = svg(f"""
<path d="M170 80 Q150 30 120 34 M230 80 Q250 30 280 34" fill="none" stroke-width="7"/>
<circle cx="118" cy="34" r="12" fill="{O}"/><circle cx="282" cy="34" r="12" fill="{O}"/>
<path d="M120 340 l-30 24 M280 340 l30 24 M150 365 l-14 22 M250 365 l14 22" fill="none" stroke-width="9"/>
<circle cx="200" cy="265" r="122" fill="#ff4d4d"/>
<path d="M200 160 V385" fill="none" stroke-width="7"/>
<g fill="{O}" stroke="none"><circle cx="140" cy="230" r="20"/><circle cx="262" cy="230" r="20"/><circle cx="125" cy="300" r="16"/><circle cx="275" cy="300" r="16"/><circle cx="165" cy="345" r="15"/><circle cx="235" cy="345" r="15"/></g>
<circle cx="200" cy="140" r="72" fill="#4b3d5c"/>
<circle cx="170" cy="130" r="20" fill="#ffffff" stroke-width="5"/><circle cx="230" cy="130" r="20" fill="#ffffff" stroke-width="5"/>
<circle cx="172" cy="134" r="11" fill="{O}"/><circle cx="228" cy="134" r="11" fill="{O}"/>
<path d="M182 170 Q200 188 218 170" fill="none" stroke="#ffffff" stroke-width="6"/>
""", arm("#4b3d5c"), shine(172, 228, 134, 11) + cheeks(150, 250, 165, 11))

# ---------------- Farm ----------------
c = "#f6f1e7"
A["goat"] = svg(f"""
{sitbody(c, "#ffffff", 305, 86, 74)}{paws("#d9cdb8")}
<path d="M160 100 Q140 40 105 52 Q130 60 140 105 Z" fill="#d9b98a"/><path d="M240 100 Q260 40 295 52 Q270 60 260 105 Z" fill="#d9b98a"/>
<ellipse cx="105" cy="150" rx="44" ry="20" fill="{c}" transform="rotate(20 105 150)"/>
<ellipse cx="295" cy="150" rx="44" ry="20" fill="{c}" transform="rotate(-20 295 150)"/>
<path d="M180 245 Q200 300 220 245 Z" fill="#e8dcc6"/>
<ellipse cx="200" cy="165" rx="74" ry="86" fill="{c}"/>
<ellipse cx="200" cy="215" rx="50" ry="34" fill="#ffd6dc"/>
<ellipse cx="185" cy="208" rx="6" ry="8" fill="{O}"/><ellipse cx="215" cy="208" rx="6" ry="8" fill="{O}"/>
{smile(200, 226, 14)}
{eyes(168, 232, 150)}
""", arm(c), shine(168, 232, 150) + cheeks(140, 260, 192))

c = "#a9a3b8"
A["donkey"] = svg(f"""
{sitbody(c, "#dcd7e6", 305, 86, 74)}{paws("#6f6880")}
<ellipse cx="148" cy="62" rx="22" ry="58" fill="{c}" transform="rotate(-18 148 62)"/>
<ellipse cx="252" cy="62" rx="22" ry="58" fill="{c}" transform="rotate(18 252 62)"/>
<ellipse cx="148" cy="66" rx="10" ry="38" fill="#ffb3c4" stroke="none" transform="rotate(-18 148 66)"/>
<ellipse cx="252" cy="66" rx="10" ry="38" fill="#ffb3c4" stroke="none" transform="rotate(18 252 66)"/>
<ellipse cx="200" cy="165" rx="72" ry="84" fill="{c}"/>
<path d="M175 92 Q190 60 200 90 Q212 58 226 94" fill="#6f6880"/>
<ellipse cx="200" cy="215" rx="58" ry="40" fill="#dcd7e6"/>
<ellipse cx="182" cy="208" rx="7" ry="9" fill="{O}"/><ellipse cx="218" cy="208" rx="7" ry="9" fill="{O}"/>
{smile(200, 228, 18)}
{eyes(168, 232, 148)}
""", arm(c), shine(168, 232, 148) + cheeks(138, 262, 188))

c = "#fff8ec"
A["rooster"] = svg(f"""
<path d="M270 250 Q360 170 340 100 Q330 170 280 210 Z" fill="#3aa860"/>
<path d="M275 260 Q380 230 372 160 Q350 220 285 235 Z" fill="#ff9f43"/>
<path d="M280 280 Q370 290 385 230 Q350 270 285 262 Z" fill="#3f9ee0"/>
<ellipse cx="200" cy="265" rx="100" ry="100" fill="{c}"/>
<path d="M120 250 Q100 300 150 330 Q160 290 150 255 Z" fill="#f0e3c8"/>
<path d="M160 80 Q165 40 190 60 Q200 25 220 58 Q245 40 245 85 Z" fill="#ff4d4d"/>
<circle cx="200" cy="140" r="68" fill="{c}"/>
<path d="M180 160 L220 160 L200 188 Z" fill="#ffd23f"/>
<path d="M192 188 Q186 220 200 222 Q214 220 208 188 Z" fill="#ff4d4d" stroke-width="5"/>
{eyes(172, 228, 132, 13)}
{feet("#ff9f43", 378)}
""", wing_arm("#f0e3c8"), shine(172, 228, 132, 13) + cheeks(150, 250, 165, 11))

c = "#a0673a"
fan = "".join(f'<ellipse cx="200" cy="150" rx="30" ry="88" fill="{col}" transform="rotate({ang} 200 240)"/>'
              for ang, col in [(-80, "#ff9f43"), (-55, "#ffd23f"), (-30, "#ff4d4d"), (-5, "#ff9f43"), (20, "#ffd23f"), (45, "#ff4d4d"), (70, "#ff9f43")])
A["turkey"] = svg(f"""
{fan}
<ellipse cx="200" cy="275" rx="96" ry="92" fill="{c}"/>
<ellipse cx="200" cy="300" rx="55" ry="55" fill="#c98b56"/>
<circle cx="200" cy="165" r="58" fill="#d9a36c"/>
<path d="M182 180 L218 180 L200 204 Z" fill="#ffd23f"/>
<path d="M205 190 Q222 220 210 240 Q196 230 200 200 Z" fill="#ff4d4d" stroke-width="5"/>
{eyes(176, 224, 158, 13)}
{feet("#ff9f43", 380)}
""", wing_arm("#7d4c26"), shine(176, 224, 158, 13) + cheeks(155, 245, 185, 10))

c = "#fdfdf8"
A["goose"] = svg(f"""
<ellipse cx="200" cy="298" rx="105" ry="78" fill="{c}"/>
<path d="M110 290 Q90 330 140 350 Q150 310 140 285 Z" fill="#ecebe2"/>
<path d="M170 300 Q160 220 175 160 L225 160 Q240 220 230 300 Z" fill="{c}"/>
<ellipse cx="200" cy="272" rx="52" ry="34" fill="{c}" stroke="none"/>
<circle cx="200" cy="120" r="62" fill="{c}"/>
<path d="M170 150 Q200 170 230 150 Q232 170 200 180 Q168 170 170 150 Z" fill="#ff9f43"/>
<path d="M150 210 Q200 232 250 210" fill="none" stroke-width="16"/><path d="M150 210 Q200 232 250 210" fill="none" stroke="#4fb3ff" stroke-width="7"/>
<circle cx="200" cy="225" r="11" fill="#4fb3ff"/>
{eyes(176, 224, 112, 13)}
{feet("#ff9f43", 382)}
""", wing_arm("#ecebe2"), shine(176, 224, 112, 13) + cheeks(155, 245, 140, 10))

c = "#ffe066"
A["chick"] = svg(f"""
<path d="M196 112 Q186 80 202 76 Q206 92 214 82 Q222 100 206 112 Z" fill="{c}"/>
<circle cx="200" cy="215" r="105" fill="{c}"/>
<path d="M98 220 Q80 250 110 270 Q118 245 110 220 Z" fill="#f7c948"/>
<path d="M95 280 L120 255 L145 285 L170 255 L200 285 L230 255 L255 285 L280 255 L305 280 Q300 375 200 378 Q100 375 95 280 Z" fill="#fffdf6"/>
<path d="M182 202 L218 202 L200 226 Z" fill="#ff9f43"/>
{eyes(165, 235, 180, 14)}
""", wing_arm("#f7c948"), shine(165, 235, 180, 14) + cheeks(138, 262, 214, 13))

# ---------------- Sea ----------------
c = "#ff9f43"
A["fish"] = svg(f"""
<path d="M300 230 Q380 170 385 150 Q392 240 385 320 Q370 300 300 260 Z" fill="{c}"/>
<path d="M150 135 Q200 70 260 135 Z" fill="{c}"/>
<ellipse cx="200" cy="240" rx="128" ry="108" fill="{c}"/>
<path d="M150 158 Q132 240 150 322" fill="none" stroke="#ffffff" stroke-width="24"/>
<path d="M250 158 Q268 240 250 322" fill="none" stroke="#ffffff" stroke-width="24"/>
<path d="M82 250 Q40 270 60 310 Q90 290 100 270 Z" fill="#ff7a1a"/>
<ellipse cx="200" cy="265" rx="16" ry="14" fill="#ff6b8a"/>
{eyes(165, 235, 205, 17)}
<g fill="none" stroke="#7fc8ff" stroke-width="5"><circle cx="120" cy="80" r="12"/><circle cx="95" cy="45" r="8"/></g>
""", wing_arm("#ff7a1a"), shine(165, 235, 205, 17) + cheeks(135, 265, 245, 13))

c = "#c78bf0"
tent = "".join(f'<path d="M{x} 260 Q{x + dx} 320 {x + dx * 2} 360 Q{x + dx * 2 + 10} 385 {x + dx * 2 + 30} 365 Q{x + dx + 25} 320 {x + 36} 260 Z" fill="{c}"/>'
               for x, dx in [(105, -15), (140, -8), (175, 0), (210, 8), (245, 15)])
A["octopus"] = svg(f"""
{tent}
<ellipse cx="200" cy="175" rx="112" ry="118" fill="{c}"/>
<g fill="#e3b8ff" stroke="none"><circle cx="150" cy="95" r="14"/><circle cx="250" cy="100" r="10"/><circle cx="215" cy="75" r="8"/></g>
{smile(200, 228, 20)}
{eyes(160, 240, 185, 17)}
""", arm(c), shine(160, 240, 185, 17) + cheeks(128, 272, 225, 14))

c = "#ff6b5b"
A["crab"] = svg(f"""
<path d="M110 300 l-45 25 M115 330 l-40 35 M290 300 l45 25 M285 330 l40 35" fill="none" stroke-width="12"/>
<path d="M110 300 l-45 25 M115 330 l-40 35 M290 300 l45 25 M285 330 l40 35" fill="none" stroke="{c}" stroke-width="5"/>
<path d="M120 250 Q70 220 80 160" fill="none" stroke-width="22"/><path d="M120 250 Q70 220 80 160" fill="none" stroke="{c}" stroke-width="10"/>
<path d="M280 250 Q330 220 320 160" fill="none" stroke-width="22"/><path d="M280 250 Q330 220 320 160" fill="none" stroke="{c}" stroke-width="10"/>
<path d="M80 165 Q40 150 45 110 Q60 80 95 95 L80 120 L108 128 Q112 160 80 165 Z" fill="{c}"/>
<path d="M320 165 Q360 150 355 110 Q340 80 305 95 L320 120 L292 128 Q288 160 320 165 Z" fill="{c}"/>
<path d="M170 210 V150 M230 210 V150" fill="none" stroke-width="10"/>
<ellipse cx="200" cy="280" rx="122" ry="85" fill="{c}"/>
<circle cx="170" cy="142" r="24" fill="#ffffff"/><circle cx="230" cy="142" r="24" fill="#ffffff"/>
<circle cx="172" cy="146" r="13" fill="{O}"/><circle cx="228" cy="146" r="13" fill="{O}"/>
{smile(200, 280, 24)}
""", arm(c), shine(172, 228, 146, 13) + cheeks(140, 260, 285, 14))

c = "#9fdd7a"
A["turtle"] = svg(f"""
<ellipse cx="200" cy="285" rx="140" ry="100" fill="#4fae45"/>
<g fill="none" stroke="#3b8f35" stroke-width="6"><path d="M85 260 L120 230 L160 250 M240 250 L280 230 L315 260 M90 330 L130 320 M270 320 L310 330"/></g>
<ellipse cx="200" cy="305" rx="78" ry="70" fill="#f3e3a0"/>
<path d="M150 290 H250 M155 325 H245" fill="none" stroke="#d9c37a" stroke-width="6"/>
{paws(c, 375, 60)}
<circle cx="200" cy="160" r="74" fill="{c}"/>
{smile(200, 192, 18)}
{eyes(170, 230, 148, 14)}
""", arm(c), shine(170, 230, 148, 14) + cheeks(145, 255, 182))

c = "#6ab6e8"
A["dolphin"] = svg(f"""
<path d="M200 330 Q260 380 330 360 Q300 340 310 300 Q280 330 240 320 Z" fill="#4f9fd6"/>
<path d="M200 70 Q250 30 260 60 Q240 70 235 100 Z" fill="#4f9fd6"/>
<path d="M200 70 Q300 90 300 230 Q300 350 200 355 Q100 350 100 230 Q100 90 200 70 Z" fill="{c}"/>
<path d="M140 210 Q200 250 260 210 Q270 330 200 345 Q130 330 140 210 Z" fill="#dff2ff" stroke="none"/>
<path d="M105 240 Q60 270 70 310 Q100 290 115 270 Z" fill="#4f9fd6"/>
<ellipse cx="200" cy="200" rx="48" ry="28" fill="#a8dbff"/>
{smile(200, 208, 22)}
<circle cx="200" cy="105" r="6" fill="{O}"/>
{eyes(165, 235, 160, 14)}
""", wing_arm("#4f9fd6"), shine(165, 235, 160, 14) + cheeks(138, 262, 200))

c = "#5b8def"
A["whale"] = svg(f"""
<path d="M200 70 Q190 40 175 30 M200 70 Q200 30 200 22 M200 70 Q210 40 225 30" fill="none" stroke="#7fc8ff" stroke-width="10"/>
<path d="M320 250 Q360 200 395 205 Q380 240 350 250 Q385 265 390 300 Q355 300 320 280 Z" fill="{c}"/>
<path d="M200 85 Q345 85 345 245 Q345 370 200 370 Q55 370 55 245 Q55 85 200 85 Z" fill="{c}"/>
<ellipse cx="200" cy="320" rx="105" ry="45" fill="#dbe8ff" stroke="none"/>
{smile(200, 245, 30)}
{eyes(150, 250, 200, 16)}
""", wing_arm("#4675d6"), shine(150, 250, 200, 16) + cheeks(115, 285, 240, 15))

c = "#a9b4c2"
A["seal"] = svg(f"""
<path d="M150 365 Q110 395 95 370 Q120 350 150 345 Z M250 365 Q290 395 305 370 Q280 350 250 345 Z" fill="#8f9aab"/>
<path d="M200 140 Q300 160 290 280 Q285 370 200 370 Q115 370 110 280 Q100 160 200 140 Z" fill="{c}"/>
<ellipse cx="200" cy="300" rx="55" ry="60" fill="#d8dee6" stroke="none"/>
<path d="M115 260 Q70 300 85 335 Q115 310 130 290 Z" fill="#8f9aab"/>
<circle cx="200" cy="150" r="82" fill="{c}"/>
<ellipse cx="183" cy="190" rx="26" ry="20" fill="#e6ebf1"/><ellipse cx="217" cy="190" rx="26" ry="20" fill="#e6ebf1"/>
<ellipse cx="200" cy="175" rx="16" ry="11" fill="{O}"/>
<g fill="{O}" stroke="none"><circle cx="175" cy="190" r="3"/><circle cx="185" cy="198" r="3"/><circle cx="225" cy="190" r="3"/><circle cx="215" cy="198" r="3"/></g>
{eyes(160, 240, 135, 17)}
{whiskers(200, 190, 40)}
""", wing_arm("#8f9aab"), shine(160, 240, 135, 17) + cheeks(132, 268, 175))

import math
pts = []
for i in range(10):
    a = -math.pi / 2 + i * math.pi / 5
    r = 175 if i % 2 == 0 else 80
    pts.append(f"{200 + r * math.cos(a):.0f},{225 + r * math.sin(a):.0f}")
A["starfish"] = svg(f"""
<polygon points="{' '.join(pts)}" fill="#ffb84d" stroke-width="22"/>
<polygon points="{' '.join(pts)}" fill="#ffb84d" stroke="#ffb84d" stroke-width="8"/>
<g fill="#ffe0a3" stroke="none"><circle cx="200" cy="95" r="9"/><circle cx="320" cy="185" r="9"/><circle cx="280" cy="330" r="9"/><circle cx="120" cy="330" r="9"/><circle cx="80" cy="185" r="9"/></g>
{smile(200, 245, 20)}
{eyes(170, 230, 210, 15)}
""", arm("#ffb84d"), shine(170, 230, 210, 15) + cheeks(145, 255, 245))

c = "#ffcf3f"
A["seahorse"] = svg(f"""
<path d="M180 320 Q150 380 190 385 Q230 385 225 350 Q220 325 195 335" fill="none" stroke-width="30"/>
<path d="M180 320 Q150 380 190 385 Q230 385 225 350 Q220 325 195 335" fill="none" stroke="{c}" stroke-width="16"/>
<path d="M140 180 Q100 200 110 250 Q130 230 150 230 Z" fill="#ff9f43"/>
<ellipse cx="195" cy="250" rx="70" ry="92" fill="{c}"/>
<path d="M210 175 Q250 240 235 320" fill="none" stroke="#ffe999" stroke-width="22"/>
<path d="M150 72 L160 50 L175 70 L190 44 L200 70 L215 50 L218 80 Z" fill="#ff9f43"/>
<circle cx="200" cy="125" r="62" fill="{c}"/>
<path d="M245 128 L310 120 Q328 132 310 146 L245 150 Z" fill="{c}"/>
{eyes(180, 225, 115, 13)}
""", wing_arm("#ff9f43"), shine(180, 225, 115, 13) + cheeks(165, 240, 145, 10))

c = "#9a6b45"
A["otter"] = svg(f"""
<path d="M270 340 Q350 350 360 290 Q330 320 280 310 Z" fill="#7d5434"/>
{sitbody(c, "#e8cfaf", 305, 86, 74)}{paws("#7d5434")}
<circle cx="130" cy="110" r="22" fill="{c}"/><circle cx="270" cy="110" r="22" fill="{c}"/>
<circle cx="200" cy="170" r="82" fill="{c}"/>
<ellipse cx="200" cy="205" rx="62" ry="45" fill="#e8cfaf"/>
<ellipse cx="200" cy="188" rx="16" ry="11" fill="{O}"/>
{wmouth(200, 206, 14)}
{eyes(165, 235, 155)}
{whiskers(200, 205, 40)}
<path d="M175 290 Q200 255 225 290 Q200 300 175 290 Z" fill="#ffb3c4" stroke-width="5"/>
<path d="M188 288 L195 268 M200 290 V262 M212 288 L205 268" fill="none" stroke-width="4"/>
""", arm(c), shine(165, 235, 155) + cheeks(135, 265, 200))

# ---------------- Snow ----------------
c = "#2f3a56"
A["penguin"] = svg(f"""
<path d="M150 370 Q125 390 150 395 L185 392 Z M250 370 Q275 390 250 395 L215 392 Z" fill="#ff9f43"/>
<ellipse cx="200" cy="235" rx="115" ry="148" fill="{c}"/>
<path d="M88 220 Q50 280 80 320 Q100 280 110 240 Z" fill="{c}"/>
<path d="M200 140 Q120 90 115 180 Q110 250 140 300 Q170 370 200 372 Q230 370 260 300 Q290 250 285 180 Q280 90 200 140 Z" fill="#ffffff"/>
<path d="M180 180 L220 180 L200 205 Z" fill="#ff9f43"/>
<path d="M118 228 Q200 262 282 228" fill="none" stroke-width="30"/><path d="M118 228 Q200 262 282 228" fill="none" stroke="#ff4d4d" stroke-width="18"/>
<path d="M250 240 L262 300 L240 300 Z" fill="#ff4d4d"/>
{eyes(165, 235, 158, 14)}
""", wing_arm(c), shine(165, 235, 158, 14) + cheeks(140, 260, 195))

c = "#f7f8fc"
A["polarbear"] = svg(f"""
{sitbody(c, "#ffffff", 305, 92, 76)}{paws("#e9ecf5", 372, 44)}
<circle cx="130" cy="100" r="28" fill="{c}"/><circle cx="270" cy="100" r="28" fill="{c}"/>
<circle cx="130" cy="100" r="14" fill="#ffd6dc" stroke="none"/><circle cx="270" cy="100" r="14" fill="#ffd6dc" stroke="none"/>
<circle cx="200" cy="168" r="88" fill="{c}"/>
<ellipse cx="200" cy="205" rx="44" ry="34" fill="#ffffff"/>
<ellipse cx="200" cy="190" rx="17" ry="12" fill="{O}"/>
{wmouth(200, 208, 14)}
{eyes(165, 235, 155)}
<path d="M130 240 Q200 268 270 240" fill="none" stroke-width="26"/><path d="M130 240 Q200 268 270 240" fill="none" stroke="#4fb3ff" stroke-width="14"/>
""", arm(c), shine(165, 235, 155) + cheeks(135, 265, 195))

c = "#b07a56"
A["walrus"] = svg(f"""
<path d="M120 340 Q80 375 100 390 L150 375 Z M280 340 Q320 375 300 390 L250 375 Z" fill="#8f5f3f"/>
<path d="M200 80 Q330 85 330 240 Q330 375 200 375 Q70 375 70 240 Q70 85 200 80 Z" fill="{c}"/>
<path d="M175 235 Q170 300 182 310 Q192 300 190 238 Z M225 235 Q230 300 218 310 Q208 300 210 238 Z" fill="#ffffff"/>
<circle cx="172" cy="215" r="34" fill="#d8a885"/><circle cx="228" cy="215" r="34" fill="#d8a885"/>
<ellipse cx="200" cy="190" rx="20" ry="13" fill="#ff8fa3"/>
<g fill="{O}" stroke="none"><circle cx="158" cy="210" r="3.5"/><circle cx="170" cy="225" r="3.5"/><circle cx="182" cy="212" r="3.5"/><circle cx="242" cy="210" r="3.5"/><circle cx="230" cy="225" r="3.5"/><circle cx="218" cy="212" r="3.5"/></g>
{eyes(160, 240, 150, 14)}
""", wing_arm("#8f5f3f"), shine(160, 240, 150, 14) + cheeks(125, 275, 190))

c = "#f28c38"
A["fox"] = svg(f"""
<path d="M260 350 Q370 360 360 250 Q350 200 320 190 Q330 260 250 320 Z" fill="{c}"/>
<path d="M360 250 Q350 200 320 190 Q320 230 340 255 Z" fill="#ffffff" stroke-width="5"/>
{sitbody(c, "#ffffff", 305, 82, 74)}{paws("#5a3b2a")}
<path d="M130 135 L115 50 L185 105 Z" fill="{c}"/><path d="M270 135 L285 50 L215 105 Z" fill="{c}"/>
<path d="M135 120 L126 72 L165 105 Z" fill="#5a3b2a" stroke="none"/><path d="M265 120 L274 72 L235 105 Z" fill="#5a3b2a" stroke="none"/>
<path d="M200 90 Q285 90 290 165 Q292 200 250 225 Q220 240 200 240 Q180 240 150 225 Q108 200 110 165 Q115 90 200 90 Z" fill="{c}"/>
<path d="M112 175 Q150 170 200 240 Q250 170 288 175 Q292 205 250 228 Q220 245 200 245 Q180 245 150 228 Q108 205 112 175 Z" fill="#ffffff"/>
<ellipse cx="200" cy="208" rx="14" ry="10" fill="{O}"/>
{wmouth(200, 224, 12)}
{eyes(162, 238, 160, 14)}
""", arm(c), shine(162, 238, 160, 14) + cheeks(140, 260, 200, 10))

c = "#a66a3c"
A["reindeer"] = svg(f"""
<g fill="none" stroke-width="20"><path d="M150 100 Q120 50 135 10 M135 55 Q100 45 90 20 M145 80 Q110 80 98 60"/><path d="M250 100 Q280 50 265 10 M265 55 Q300 45 310 20 M255 80 Q290 80 302 60"/></g>
<g fill="none" stroke="#e3c08a" stroke-width="8"><path d="M150 100 Q120 50 135 10 M135 55 Q100 45 90 20 M145 80 Q110 80 98 60"/><path d="M250 100 Q280 50 265 10 M265 55 Q300 45 310 20 M255 80 Q290 80 302 60"/></g>
{sitbody(c, "#f0d7b8", 305, 86, 74)}{paws("#6d4426")}
<ellipse cx="112" cy="140" rx="36" ry="17" fill="{c}" transform="rotate(25 112 140)"/>
<ellipse cx="288" cy="140" rx="36" ry="17" fill="{c}" transform="rotate(-25 288 140)"/>
<ellipse cx="200" cy="168" rx="76" ry="82" fill="{c}"/>
<ellipse cx="200" cy="212" rx="44" ry="32" fill="#f0d7b8"/>
<circle cx="200" cy="200" r="17" fill="#ff4d4d"/>
{smile(200, 222, 14)}
{eyes(168, 232, 155)}
<path d="M140 245 Q200 270 260 245" fill="none" stroke-width="20"/><path d="M140 245 Q200 270 260 245" fill="none" stroke="#3aa860" stroke-width="9"/>
<circle cx="200" cy="268" r="13" fill="#ffd23f"/>
""", arm(c), shine(168, 232, 155) + cheeks(138, 262, 195), )

c = "#2f3a56"
A["puffin"] = svg(f"""
<path d="M150 370 Q125 390 150 395 L185 392 Z M250 370 Q275 390 250 395 L215 392 Z" fill="#ff7a1a"/>
<ellipse cx="200" cy="245" rx="110" ry="135" fill="{c}"/>
<path d="M92 230 Q55 285 85 325 Q105 285 115 250 Z" fill="{c}"/>
<ellipse cx="200" cy="300" rx="70" ry="72" fill="#ffffff"/>
<ellipse cx="200" cy="165" rx="88" ry="72" fill="#f2f2f2"/>
<path d="M170 175 Q200 160 230 175 Q228 225 200 240 Q172 225 170 175 Z" fill="#ff7a1a"/>
<path d="M176 195 Q200 186 224 195" fill="none" stroke="#ffd23f" stroke-width="8"/>
<path d="M172 178 Q200 166 228 178" fill="none" stroke="#6a7a96" stroke-width="5"/>
{eyes(160, 240, 150, 13)}
""", wing_arm(c), shine(160, 240, 150, 13) + cheeks(135, 265, 180))

c = "#7a4e2d"
ant = '<path d="M150 105 Q90 105 70 60 Q95 70 100 40 Q115 70 125 45 Q130 75 140 60 Q150 85 160 95 Z" fill="#e3c08a"/>'
A["moose"] = svg(f"""
{ant}<g transform="translate(400 0) scale(-1 1)">{ant}</g>
{sitbody(c, "#b8885e", 305, 88, 74)}{paws("#4d301b")}
<ellipse cx="128" cy="135" rx="30" ry="15" fill="{c}" transform="rotate(25 128 135)"/>
<ellipse cx="272" cy="135" rx="30" ry="15" fill="{c}" transform="rotate(-25 272 135)"/>
<ellipse cx="200" cy="155" rx="70" ry="72" fill="{c}"/>
<ellipse cx="200" cy="208" rx="58" ry="44" fill="#a87650"/>
<ellipse cx="182" cy="205" rx="7" ry="10" fill="{O}"/><ellipse cx="218" cy="205" rx="7" ry="10" fill="{O}"/>
{smile(200, 228, 16)}
{eyes(170, 230, 140, 14)}
""", arm(c), shine(170, 230, 140, 14) + cheeks(142, 258, 175))

c = "#a0724a"
A["owl"] = svg(f"""
<path d="M120 90 L105 40 L160 75 Z M280 90 L295 40 L240 75 Z" fill="{c}"/>
<ellipse cx="200" cy="225" rx="125" ry="150" fill="{c}"/>
<ellipse cx="200" cy="285" rx="80" ry="80" fill="#f3dfc0"/>
<path d="M165 260 q10 10 20 0 M215 260 q10 10 20 0 M190 290 q10 10 20 0 M165 320 q10 10 20 0 M215 320 q10 10 20 0" fill="none" stroke="#c9a77d" stroke-width="5"/>
<path d="M80 220 Q55 280 90 330 Q110 280 110 230 Z" fill="#8a5f3c"/>
<circle cx="155" cy="160" r="48" fill="#f3dfc0"/><circle cx="245" cy="160" r="48" fill="#f3dfc0"/>
<path d="M185 190 L215 190 L200 215 Z" fill="#ffb02e"/>
{eyes(155, 245, 160, 22)}
{feet("#ffb02e", 384)}
""", wing_arm("#8a5f3c"), shine(155, 245, 160, 22) + cheeks(115, 285, 200, 12))

# ---------------- Jungle ----------------
c = "#9b6339"
A["monkey"] = svg(f"""
<path d="M280 340 Q360 340 350 270 Q340 230 310 250 Q330 270 320 300 Q305 320 270 315" fill="none" stroke-width="22"/>
<path d="M280 340 Q360 340 350 270 Q340 230 310 250 Q330 270 320 300 Q305 320 270 315" fill="none" stroke="{c}" stroke-width="10"/>
{sitbody(c, "#f2d2a9", 305, 84, 74)}{paws("#f2d2a9")}
<circle cx="112" cy="165" r="34" fill="{c}"/><circle cx="288" cy="165" r="34" fill="{c}"/>
<circle cx="112" cy="165" r="18" fill="#f2d2a9" stroke="none"/><circle cx="288" cy="165" r="18" fill="#f2d2a9" stroke="none"/>
<circle cx="200" cy="165" r="85" fill="{c}"/>
<path d="M200 128 Q230 95 260 130 Q290 175 255 215 Q230 245 200 245 Q170 245 145 215 Q110 175 140 130 Q170 95 200 128 Z" fill="#f2d2a9"/>
<g fill="{O}" stroke="none"><ellipse cx="192" cy="190" rx="4" ry="5"/><ellipse cx="208" cy="190" rx="4" ry="5"/></g>
<path d="M170 210 Q200 236 230 210" fill="none" stroke-width="6"/>
{eyes(172, 228, 160, 14)}
<path d="M225 285 Q270 270 268 230 Q250 262 222 268 Z" fill="#ffe066"/>
""", arm(c), shine(172, 228, 160, 14) + cheeks(150, 250, 200, 11))

c = "#ef4b4b"
A["parrot"] = svg(f"""
<path d="M180 330 L170 395 L200 380 L230 395 L220 330 Z" fill="#3f9ee0"/>
<ellipse cx="200" cy="255" rx="100" ry="115" fill="{c}"/>
<path d="M100 230 Q70 300 120 345 Q130 290 125 240 Z" fill="#3f9ee0"/>
<path d="M105 250 Q90 290 115 320" fill="none" stroke="#ffd23f" stroke-width="10"/>
<path d="M180 70 Q190 40 205 60 Q215 35 228 72 Z" fill="{c}"/>
<circle cx="200" cy="150" r="78" fill="{c}"/>
<ellipse cx="160" cy="150" rx="30" ry="36" fill="#ffffff" stroke="none"/><ellipse cx="240" cy="150" rx="30" ry="36" fill="#ffffff" stroke="none"/>
<path d="M178 165 Q200 145 222 165 Q230 205 200 230 Q205 200 185 185 Z" fill="#fff1dc"/>
<path d="M182 190 Q200 215 205 228 Q215 200 200 192 Z" fill="{O}" stroke-width="3"/>
{eyes(160, 240, 145, 14)}
""", wing_arm("#3f9ee0"), shine(160, 240, 145, 14) + cheeks(140, 260, 185, 10))

c = "#2f2f3a"
A["toucan"] = svg(f"""
<path d="M165 340 L160 392 L200 380 L240 392 L235 340 Z" fill="{c}"/>
<ellipse cx="200" cy="250" rx="100" ry="120" fill="{c}"/>
<path d="M100 240 Q75 300 115 340 Q125 290 125 245 Z" fill="#1f1f28"/>
<path d="M200 140 Q130 150 135 240 Q150 300 200 300 Q250 300 265 240 Q270 150 200 140 Z" fill="#ffe066"/>
<circle cx="200" cy="140" r="72" fill="{c}"/>
<circle cx="168" cy="135" r="22" fill="#4fb3ff" stroke-width="5"/><circle cx="232" cy="135" r="22" fill="#4fb3ff" stroke-width="5"/>
<path d="M170 170 Q200 150 230 170 Q270 200 250 260 Q225 300 200 290 Q215 245 200 225 Q180 205 170 170 Z" fill="#ff9f43"/>
<path d="M232 236 Q248 262 236 286 Q225 300 200 290 Q215 260 210 240 Z" fill="#ff4d4d" stroke="none"/>
<path d="M172 172 Q200 155 228 172" fill="none" stroke="#3aa860" stroke-width="7"/>
<path d="M170 170 Q200 150 230 170 Q270 200 250 260 Q225 300 200 290 Q215 245 200 225 Q180 205 170 170 Z" fill="none"/>
{eyes(168, 232, 137, 12)}
""", wing_arm("#1f1f28"), shine(168, 232, 137, 12))

c = "#ffd45c"
sp = "#c9853c"
A["giraffe"] = svg(f"""
{sitbody(c, "#fff1c9", 318, 84, 64)}{paws("#a46a2c", 378)}
<path d="M172 260 L178 150 L222 150 L228 260 Z" fill="{c}"/>
<g fill="{sp}" stroke="none"><ellipse cx="200" cy="215" rx="14" ry="12"/><ellipse cx="192" cy="180" rx="10" ry="9"/><ellipse cx="135" cy="300" rx="14" ry="12"/><ellipse cx="265" cy="300" rx="14" ry="12"/><ellipse cx="150" cy="340" rx="10" ry="9"/><ellipse cx="250" cy="342" rx="10" ry="9"/></g>
<path d="M170 60 V25 M230 60 V25" fill="none" stroke-width="12"/><circle cx="170" cy="22" r="11" fill="#a46a2c"/><circle cx="230" cy="22" r="11" fill="#a46a2c"/>
<ellipse cx="128" cy="85" rx="30" ry="14" fill="{c}" transform="rotate(20 128 85)"/>
<ellipse cx="272" cy="85" rx="30" ry="14" fill="{c}" transform="rotate(-20 272 85)"/>
<ellipse cx="200" cy="100" rx="68" ry="62" fill="{c}"/>
<ellipse cx="200" cy="142" rx="48" ry="30" fill="#f2c58a"/>
<g fill="{O}" stroke="none"><ellipse cx="186" cy="138" rx="5" ry="6"/><ellipse cx="214" cy="138" rx="5" ry="6"/></g>
{smile(200, 152, 14)}
{eyes(172, 228, 88, 13)}
""", arm(c), shine(172, 228, 88, 13) + cheeks(145, 255, 120, 11))

c = "#fbfbfb"
st = "#33313b"
A["zebra"] = svg(f"""
{sitbody(c, "#ffffff", 305, 86, 74)}{paws(st)}
<g fill="none" stroke="{st}" stroke-width="12"><path d="M125 270 Q145 285 130 305 M120 320 Q145 335 135 355 M275 270 Q255 285 270 305 M280 320 Q255 335 265 355"/></g>
<path d="M175 95 L170 60 L188 82 L196 50 L206 80 L218 52 L222 88 Z" fill="{st}"/>
<ellipse cx="135" cy="105" rx="18" ry="34" fill="{c}" transform="rotate(-25 135 105)"/>
<ellipse cx="265" cy="105" rx="18" ry="34" fill="{c}" transform="rotate(25 265 105)"/>
<ellipse cx="200" cy="160" rx="72" ry="84" fill="{c}"/>
<g fill="none" stroke="{st}" stroke-width="10"><path d="M134 140 Q150 150 140 170 M266 140 Q250 150 260 170 M170 100 Q185 115 175 125 M230 100 Q215 115 225 125"/></g>
<ellipse cx="200" cy="210" rx="56" ry="40" fill="#6a6772"/>
<ellipse cx="182" cy="205" rx="7" ry="9" fill="{O}"/><ellipse cx="218" cy="205" rx="7" ry="9" fill="{O}"/>
<path d="M180 228 Q200 240 220 228" fill="none" stroke="#ffffff" stroke-width="5"/>
{eyes(168, 232, 150)}
""", arm(c), shine(168, 232, 150) + cheeks(138, 262, 185))

c = "#a58ccf"
A["hippo"] = svg(f"""
{sitbody(c, "#c8b4e8", 310, 96, 72)}{paws("#8a72b5", 375, 46)}
<circle cx="135" cy="95" r="22" fill="{c}"/><circle cx="265" cy="95" r="22" fill="{c}"/>
<circle cx="135" cy="95" r="10" fill="#ffb3c4" stroke="none"/><circle cx="265" cy="95" r="10" fill="#ffb3c4" stroke="none"/>
<ellipse cx="200" cy="145" rx="88" ry="62" fill="{c}"/>
<ellipse cx="200" cy="215" rx="108" ry="62" fill="#c8b4e8"/>
<ellipse cx="170" cy="195" rx="9" ry="7" fill="{O}"/><ellipse cx="230" cy="195" rx="9" ry="7" fill="{O}"/>
<path d="M150 235 Q200 260 250 235" fill="none" stroke-width="6"/>
<rect x="160" y="238" width="16" height="16" rx="3" fill="#ffffff" stroke-width="4"/><rect x="224" y="238" width="16" height="16" rx="3" fill="#ffffff" stroke-width="4"/>
{eyes(165, 235, 128, 14)}
""", arm(c), shine(165, 235, 128, 14) + cheeks(115, 285, 215, 13))

c = "#ffffff"
k = "#2f2f3a"
A["panda"] = svg(f"""
<path d="M290 380 L330 150" fill="none" stroke-width="24"/><path d="M290 380 L330 150" fill="none" stroke="#7ed957" stroke-width="12"/>
<path d="M326 175 Q360 160 370 140 Q340 145 327 165 Z" fill="#7ed957"/>
<ellipse cx="200" cy="300" rx="92" ry="78" fill="{k}"/>
<ellipse cx="200" cy="310" rx="62" ry="60" fill="{c}"/>
{paws(k, 372, 44)}
<circle cx="125" cy="100" r="32" fill="{k}"/><circle cx="275" cy="100" r="32" fill="{k}"/>
<circle cx="200" cy="168" r="88" fill="{c}"/>
<ellipse cx="160" cy="160" rx="24" ry="32" fill="{k}" transform="rotate(30 160 160)"/>
<ellipse cx="240" cy="160" rx="24" ry="32" fill="{k}" transform="rotate(-30 240 160)"/>
<ellipse cx="200" cy="200" rx="16" ry="11" fill="{k}"/>
{wmouth(200, 216, 13)}
<circle cx="163" cy="158" r="11" fill="#ffffff" stroke="none"/><circle cx="237" cy="158" r="11" fill="#ffffff" stroke="none"/>
<circle cx="165" cy="160" r="7" fill="{O}" stroke="none"/><circle cx="235" cy="160" r="7" fill="{O}" stroke="none"/>
""", arm(k), cheeks(135, 265, 205))

c = "#a9a9b8"
A["koala"] = svg(f"""
{sitbody(c, "#ececf3", 305, 88, 76)}{paws("#ececf3")}
<circle cx="110" cy="120" r="52" fill="{c}"/><circle cx="290" cy="120" r="52" fill="{c}"/>
<circle cx="110" cy="122" r="30" fill="#ececf3" stroke="none"/><circle cx="290" cy="122" r="30" fill="#ececf3" stroke="none"/>
<circle cx="200" cy="170" r="88" fill="{c}"/>
<ellipse cx="200" cy="190" rx="26" ry="34" fill="#4a4a5a"/>
<ellipse cx="193" cy="178" rx="6" ry="9" fill="#ffffff" stroke="none" opacity="0.6"/>
{smile(200, 236, 14)}
{eyes(155, 245, 160, 13)}
<path d="M120 320 Q90 300 95 270 Q120 280 128 300 Z" fill="#7ed957"/>
""", arm(c), shine(155, 245, 160, 13) + cheeks(130, 270, 205))

c = "#b48a63"
A["sloth"] = svg(f"""
{sitbody(c, "#d8b996", 305, 88, 76)}
<path d="M125 270 Q100 330 140 372 M275 270 Q300 330 260 372" fill="none" stroke-width="36"/>
<path d="M125 270 Q100 330 140 372 M275 270 Q300 330 260 372" fill="none" stroke="{c}" stroke-width="22"/>
<path d="M135 372 l-6 16 M145 374 l0 16 M265 372 l6 16 M255 374 l0 16" fill="none" stroke="#f3e6d0" stroke-width="7"/>
<circle cx="200" cy="165" r="88" fill="{c}"/>
<ellipse cx="200" cy="175" rx="72" ry="60" fill="#f2dfc2"/>
<path d="M186 148 Q160 140 136 172 Q160 190 186 170 Z M214 148 Q240 140 264 172 Q240 190 214 170 Z" fill="#6d4a2e" stroke="none"/>
<ellipse cx="200" cy="190" rx="14" ry="10" fill="{O}"/>
{smile(200, 208, 16)}
{eyes(165, 235, 160, 11)}
""", arm(c), shine(165, 235, 160, 11) + cheeks(150, 250, 205, 10))


if __name__ == "__main__":
    out = sys.argv[1]
    os.makedirs(out, exist_ok=True)
    for n, s in A.items():
        open(os.path.join(out, n + ".svg"), "w").write(s)
    print(len(A), "animals")
