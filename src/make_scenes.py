"""Draws the hiding places for Levels 2-6 (600x700 stage, same style as the Level 1 house).
Every layer uses the same 600x700 box so the game can stack them over the doorway
(x160 y349 w280 h321, the same doorway as the house).
Usage: python3 make_scenes.py <out_dir>
"""
import math, os, random, sys

O = "#3b2a20"
G = f'stroke="{O}" stroke-width="7" stroke-linejoin="round" stroke-linecap="round"'
ARCH = "M160 670 V489 A140 140 0 0 1 440 489 V670 Z"


def wrap(inner, vb="0 0 600 700"):
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{vb}">\n{inner}\n</svg>\n'


def flower(x, y, r, col, mid="#ffd23f"):
    p = "".join(f'<circle cx="{x + r * math.cos(a):.1f}" cy="{y + r * math.sin(a):.1f}" r="{r * 0.8:.1f}" fill="{col}"/>'
                for a in [i * 2 * math.pi / 5 - math.pi / 2 for i in range(5)])
    return f'<g stroke="{O}" stroke-width="4">{p}<circle cx="{x}" cy="{y}" r="{r * 0.7:.1f}" fill="{mid}"/></g>'


def blob(circles, fill, stroke_w=14, shade=None):
    """A puffy shape: outline only around the outside."""
    a = "".join(f'<circle cx="{x}" cy="{y}" r="{r}"/>' for x, y, r in circles)
    out = f'<g fill="{O}" stroke="{O}" stroke-width="{stroke_w}">{a}</g><g fill="{fill}">{a}</g>'
    if shade:
        out += "".join(f'<circle cx="{x - r * 0.25:.0f}" cy="{y - r * 0.3:.0f}" r="{r * 0.55:.0f}" fill="{shade}" opacity="0.55"/>'
                       for x, y, r in circles)
    return out


S = {}

# ---------- Level 2: garden bush (the bush itself shakes and sinks) ----------
bush_c = [(300, 430, 170), (150, 520, 125), (450, 520, 125), (200, 380, 110), (400, 380, 110),
          (70, 625, 95), (530, 625, 95), (300, 610, 175), (300, 330, 95)]
fl = "".join(flower(x, y, r, c) for x, y, r, c in
             [(190, 340, 13, "#ff8fb7"), (420, 400, 12, "#ffffff"), (300, 470, 14, "#ff8fb7"), (120, 520, 12, "#ffffff"),
              (480, 560, 13, "#ff8fb7"), (230, 600, 12, "#ffffff"), (380, 640, 12, "#ff8fb7"), (330, 280, 11, "#ffffff"),
              (90, 640, 10, "#ff8fb7"), (520, 650, 10, "#ffffff")])
leaves = "".join(f'<path d="M{x} {y} q12 -14 24 0 q-12 14 -24 0 Z" fill="#3f9a2a" stroke="none" transform="rotate({a} {x} {y})"/>'
                 for x, y, a in [(250, 420, -20), (360, 520, 30), (160, 600, -40), (440, 470, 10), (280, 650, 25), (330, 360, -30), (110, 580, 40), (500, 610, -15)])
S["bush"] = wrap(f'<g>{blob(bush_c, "#5cbf3d", shade="#7ed957")}</g>{leaves}{fl}')

# ---------- Level 3: farm barn ----------
planks = "".join(f'<path d="M{x} 300 V680" stroke="#c93a2f" stroke-width="5"/>' for x in range(90, 540, 45) if not 150 < x < 450)
S["barn"] = wrap(f"""
<g {G}>
<path d="M30 305 L85 178 L300 72 L515 178 L570 305 Z" fill="#a52c24"/>
<path d="M58 300 L104 192 L300 96 L496 192 L542 300" fill="none" stroke="#ffffff" stroke-width="10"/>
<rect x="58" y="290" width="484" height="392" fill="#e8483b"/>
</g>
{planks}
<g {G}>
<rect x="245" y="160" width="110" height="88" fill="#2e1f17"/>
<path d="M249 245 L270 215 L290 240 L305 205 L322 238 L340 212 L352 245 Z" fill="#ffd45c" stroke-width="5"/>
<rect x="245" y="160" width="110" height="88" fill="none" stroke="#ffffff" stroke-width="9"/>
<rect x="245" y="160" width="110" height="88" fill="none"/>
<rect x="148" y="337" width="304" height="345" fill="#ffffff"/>
<rect x="160" y="349" width="280" height="333" fill="#2e1f17"/>
<rect x="80" y="390" width="56" height="60" fill="#ffffff"/><path d="M80 390 L136 450 M136 390 L80 450" stroke="#e8483b" stroke-width="6"/>
<rect x="464" y="390" width="56" height="60" fill="#ffffff"/><path d="M464 390 L520 450 M520 390 L464 450" stroke="#e8483b" stroke-width="6"/>
<path d="M20 688 H580" stroke-width="9"/>
</g>
<g fill="#ffd45c" stroke="{O}" stroke-width="5" stroke-linejoin="round"><path d="M40 688 q8 -30 16 0 q6 -24 14 0 Z"/><path d="M530 688 q8 -30 16 0 q6 -24 14 0 Z"/></g>
""")


def barn_door(mirror):
    t = ' transform="translate(140 0) scale(-1 1)"' if mirror else ""
    return wrap(f"""<g{t} {G}>
<rect x="4" y="4" width="132" height="313" fill="#e8483b"/>
<rect x="18" y="18" width="104" height="285" fill="none" stroke="#ffffff" stroke-width="12"/>
<path d="M22 22 L118 299 M118 22 L22 299" stroke="#ffffff" stroke-width="12"/>
<rect x="4" y="4" width="132" height="313" fill="none"/>
<circle cx="122" cy="170" r="8" fill="#ffd23f" stroke-width="5"/>
</g>""", "0 0 140 321")


S["barn-door-l"] = barn_door(False)
S["barn-door-r"] = barn_door(True)

# ---------- Level 4: treasure chest under the sea ----------
coins = "".join(f'<circle cx="{x}" cy="{y}" r="16" fill="#ffd23f" stroke="{O}" stroke-width="4"/>'
                for x, y in [(160, 462), (195, 455), (232, 460), (268, 452), (305, 458), (340, 452), (376, 459), (410, 455), (442, 463)])
S["chest-back"] = wrap(f"""
<g {G}><path d="M100 470 Q100 440 130 440 H470 Q500 440 500 470 Z" fill="#2e1f17"/></g>
{coins}
<g fill="#fff6b8" opacity="0.8"><path d="M300 380 l8 22 22 8 -22 8 -8 22 -8 -22 -22 -8 22 -8 Z"/><path d="M200 400 l5 14 14 5 -14 5 -5 14 -5 -14 -14 -5 14 -5 Z"/><path d="M410 395 l5 14 14 5 -14 5 -5 14 -5 -14 -14 -5 14 -5 Z"/></g>
""")
S["chest-front"] = wrap(f"""
<g {G}>
<rect x="95" y="455" width="410" height="225" rx="14" fill="#b56f36"/>
<path d="M100 530 H500 M100 605 H500" stroke="#8f5426" stroke-width="6"/>
<rect x="135" y="455" width="38" height="225" fill="#ffd23f"/>
<rect x="427" y="455" width="38" height="225" fill="#ffd23f"/>
<rect x="95" y="455" width="410" height="225" rx="14" fill="none"/>
<path d="M40 690 Q300 640 560 690" fill="#f4d58d"/>
</g>
""")
S["chest-lid"] = wrap(f"""
<g {G}>
<path d="M85 458 V405 Q85 340 300 335 Q515 340 515 405 V458 Z" fill="#c47c3e"/>
<path d="M127 458 V368 Q127 360 145 356 L170 352 V458 Z" fill="#ffd23f"/>
<path d="M473 458 V368 Q473 360 455 356 L430 352 V458 Z" fill="#ffd23f"/>
<path d="M90 420 Q300 395 510 420" fill="none" stroke="#8f5426" stroke-width="6"/>
<path d="M85 458 V405 Q85 340 300 335 Q515 340 515 405 V458 Z" fill="none"/>
<rect x="80" y="446" width="440" height="20" rx="8" fill="#ffd23f"/>
</g>
""")

# ---------- Level 5: igloo ----------
rows = "".join(f'<path d="M0 {y} H600" stroke="#b9dcf2" stroke-width="5"/>' for y in [610, 530, 450, 370, 300])
cols = []
for i, (y0, y1) in enumerate([(610, 690), (530, 610), (450, 530), (370, 450), (300, 370), (230, 300)]):
    off = 0 if i % 2 == 0 else 45
    cols += [f'<path d="M{x} {y0} V{y1}" stroke="#b9dcf2" stroke-width="5"/>' for x in range(30 + off, 600, 90)]
S["igloo"] = wrap(f"""
<defs><clipPath id="dome"><path d="M18 690 A282 470 0 0 1 582 690 Z"/></clipPath></defs>
<g {G}><path d="M18 690 A282 470 0 0 1 582 690 Z" fill="#f4fbff"/></g>
<g clip-path="url(#dome)">{rows}{''.join(cols)}</g>
<g {G}><path d="M18 690 A282 470 0 0 1 582 690 Z" fill="none"/>
<path d="M138 690 V489 A162 162 0 0 1 462 489 V690 Z" fill="#e3f3ff"/>
<path d="M{ARCH[1:]}" fill="#22304a"/>
<path d="M10 690 H590" stroke-width="9"/></g>
<g fill="#ffffff" opacity="0.9"><ellipse cx="150" cy="300" rx="40" ry="18" transform="rotate(-35 150 300)"/></g>
""")
S["igloo-door"] = wrap(f"""<g {G}>
<path d="M4 321 V140 A136 136 0 0 1 276 140 V321 Z" fill="#bfe9ff"/>
<path d="M4 210 H276 M4 280 H276 M140 140 V210 M80 210 V280 M200 210 V280 M60 140 V80" stroke="#8fcff2" stroke-width="5"/>
<path d="M4 321 V140 A136 136 0 0 1 276 140 V321 Z" fill="none"/>
</g>
<g stroke="#ffffff" stroke-width="7" stroke-linecap="round" fill="none" transform="translate(140 120)">
<path d="M0 -38 V38 M-33 -19 L33 19 M-33 19 L33 -19"/><path d="M-9 -30 L0 -20 L9 -30 M-9 30 L0 20 L9 30"/></g>
<path d="M30 60 Q60 30 100 22" stroke="#ffffff" stroke-width="9" fill="none" stroke-linecap="round" opacity="0.8"/>
""", "0 0 280 321")

# ---------- Level 6: jungle tree ----------
canopy = [(300, 160, 150), (150, 215, 115), (450, 215, 115), (215, 95, 95), (385, 95, 95), (80, 290, 75), (520, 290, 75), (300, 280, 110)]
fruit = "".join(f'<circle cx="{x}" cy="{y}" r="13" fill="{c}" stroke="{O}" stroke-width="4"/>'
                for x, y, c in [(170, 150, "#ff6b5b"), (420, 130, "#ffb02e"), (300, 70, "#ff6b5b"), (95, 280, "#ffb02e"), (500, 270, "#ff6b5b"), (250, 250, "#ffb02e"), (370, 240, "#ff6b5b")])
vines = "".join(f'<path d="M{x} {y} q-12 60 4 130" fill="none" stroke="#2f7d32" stroke-width="7"/>'
                f'<ellipse cx="{x - 6}" cy="{y + 70}" rx="10" ry="16" fill="#5cbf3d" stroke="{O}" stroke-width="3"/>'
                f'<ellipse cx="{x + 2}" cy="{y + 120}" rx="10" ry="16" fill="#5cbf3d" stroke="{O}" stroke-width="3"/>'
                for x, y in [(60, 330), (545, 330), (120, 320)])
S["tree"] = wrap(f"""
<g {G}>
<path d="M95 690 Q140 640 150 560 Q170 420 175 300 L425 300 Q430 420 450 560 Q460 640 505 690 Z" fill="#9b6a3f"/>
<path d="M60 690 Q110 690 140 650 M540 690 Q490 690 460 650" fill="none" stroke-width="7"/>
</g>
<g fill="none" stroke="#7a4e2d" stroke-width="6" stroke-linecap="round"><path d="M195 330 q10 40 0 80 M405 330 q-10 40 0 80 M120 640 q15 -20 10 -45 M480 640 q-15 -20 -10 -45"/></g>
<g {G}><path d="M146 676 V489 A154 154 0 0 1 454 489 V676 Z" fill="#7a4e2d"/>
<path d="M{ARCH[1:]}" fill="#2e1f17"/></g>
{blob(canopy, "#3fa34d", shade="#6cc56f")}
{fruit}{vines}
<g {G}><path d="M20 690 H580" stroke-width="9"/></g>
""")


def leaf_curtain(mirror):
    rnd = random.Random(7 if mirror else 3)
    lv = []
    for row, y in enumerate(range(10, 340, 34)):
        for x in range(-10 + (row % 2) * 18, 160, 36):
            a = rnd.randint(-25, 25)
            col = rnd.choice(["#3fa34d", "#5cbf3d", "#2f8f3a", "#6cc56f"])
            lv.append(f'<path d="M{x} {y - 26} Q{x + 26} {y} {x} {y + 30} Q{x - 26} {y} {x} {y - 26} Z" fill="{col}" '
                      f'stroke="{O}" stroke-width="3.5" transform="rotate({a} {x} {y})"/>'
                      f'<path d="M{x} {y - 20} V{y + 24}" stroke="#2a6e2c" stroke-width="2.5" transform="rotate({a} {x} {y})"/>')
    clip = "M0 330 V140 A140 140 0 0 1 140 0 V330 Z"
    t = ' transform="translate(140 0) scale(-1 1)"' if mirror else ""
    return wrap(f"""<defs><clipPath id="c{int(mirror)}"><path d="{clip}"/></clipPath></defs>
<g{t}><g clip-path="url(#c{int(mirror)})"><rect x="0" y="0" width="140" height="330" fill="#2f8f3a"/>{''.join(lv)}</g>
<path d="{clip}" fill="none" stroke="{O}" stroke-width="7" stroke-linejoin="round"/></g>""", "0 0 140 321")


S["tree-leaves-l"] = leaf_curtain(False)
S["tree-leaves-r"] = leaf_curtain(True)


# ---------- backgrounds: 1600x300 strips that stand on the horizon ----------
def fence(col="#ffffff", y0=150, step=64):
    posts = "".join(f'<path d="M{x} 300 V{y0 + 20} L{x + 22} {y0} L{x + 44} {y0 + 20} V300 Z" fill="{col}"/>' for x in range(-20, 1620, step))
    return f'<g {G}><rect x="-10" y="{y0 + 45}" width="1620" height="22" fill="{col}"/><rect x="-10" y="{y0 + 105}" width="1620" height="22" fill="{col}"/>{posts}</g>'

def tulip(x, y, col):
    return (f'<path d="M{x} {y} V{y - 55}" stroke="#3f9a2a" stroke-width="7"/>'
            f'<path d="M{x} {y - 30} q-20 -10 -24 -30 q18 4 24 22" fill="#5cbf3d" stroke="{O}" stroke-width="4"/>'
            f'<path d="M{x - 16} {y - 70} L{x - 16} {y - 92} L{x - 6} {y - 80} L{x} {y - 96} L{x + 6} {y - 80} L{x + 16} {y - 92} L{x + 16} {y - 70} Q{x} {y - 50} {x - 16} {y - 70} Z" fill="{col}" stroke="{O}" stroke-width="4" stroke-linejoin="round"/>')

S["bg-garden"] = wrap(fence() + "".join(tulip(x, 300, c) for x, c in zip(range(40, 1600, 110), ["#ff6b8a", "#ffd23f", "#b58cf0", "#ff9f43"] * 5)), "0 0 1600 300")

def hay(x, y):
    return (f'<rect x="{x}" y="{y}" width="120" height="80" rx="18" fill="#ffd45c" stroke="{O}" stroke-width="6"/>'
            f'<path d="M{x + 20} {y + 25} h80 M{x + 15} {y + 50} h90" stroke="#e0a92e" stroke-width="5"/>')

def tree(x, y, s=1.0):
    return (f'<g transform="translate({x} {y}) scale({s})" stroke="{O}" stroke-width="6" stroke-linejoin="round">'
            f'<rect x="-14" y="-80" width="28" height="80" fill="#9b6a3f"/>'
            f'<circle cx="0" cy="-120" r="55" fill="#5cbf3d"/><circle cx="-40" cy="-95" r="35" fill="#5cbf3d"/><circle cx="40" cy="-95" r="35" fill="#5cbf3d"/>'
            f'<circle cx="-15" cy="-135" r="22" fill="#7ed957" stroke="none"/></g>')

S["bg-farm"] = wrap(f"""
<g {G}><path d="M-20 300 Q300 60 700 220 Q1000 330 1620 120 V300 Z" fill="#a8e06a"/>
<path d="M-20 300 Q500 160 900 260 Q1200 330 1620 230 V300 Z" fill="#8fd14f"/></g>
{tree(250, 210, 0.9)}{tree(1350, 160, 1.0)}
{''.join(hay(x, y) for x, y in [(520, 220), (980, 225), (1460, 222)])}
<g {G}>{''.join(f'<rect x="{x}" y="230" width="18" height="70" fill="#c08a52"/>' for x in range(0, 1600, 160))}
<rect x="-10" y="245" width="1620" height="14" fill="#c08a52"/><rect x="-10" y="275" width="1620" height="14" fill="#c08a52"/></g>
""", "0 0 1600 300")

def weed(x, h, col):
    return (f'<path d="M{x} 300 Q{x - 30} {300 - h * 0.25} {x} {300 - h * 0.5} Q{x + 30} {300 - h * 0.75} {x} {300 - h}" '
            f'fill="none" stroke="{O}" stroke-width="26" stroke-linecap="round"/>'
            f'<path d="M{x} 300 Q{x - 30} {300 - h * 0.25} {x} {300 - h * 0.5} Q{x + 30} {300 - h * 0.75} {x} {300 - h}" '
            f'fill="none" stroke="{col}" stroke-width="14" stroke-linecap="round"/>')

def coral(x, col):
    return (f'<g stroke="{O}" stroke-width="22" stroke-linecap="round" fill="none"><path d="M{x} 300 V200 M{x} 250 L{x - 40} 200 V160 M{x} 230 L{x + 40} 180 V140"/></g>'
            f'<g stroke="{col}" stroke-width="10" stroke-linecap="round" fill="none"><path d="M{x} 300 V200 M{x} 250 L{x - 40} 200 V160 M{x} 230 L{x + 40} 180 V140"/></g>')

S["bg-sea"] = wrap(f"""
{weed(80, 260, '#3fa34d')}{weed(150, 180, '#5cbf3d')}{coral(330, '#ff8fb7')}{weed(560, 220, '#3fa34d')}
{coral(900, '#ff9f43')}{weed(1080, 250, '#5cbf3d')}{weed(1140, 170, '#3fa34d')}{coral(1330, '#b58cf0')}{weed(1520, 230, '#5cbf3d')}
<g {G}><ellipse cx="700" cy="300" rx="90" ry="45" fill="#9aa6b8"/><ellipse cx="1250" cy="300" rx="70" ry="35" fill="#8794a8"/></g>
""", "0 0 1600 300")

def pine(x, y, s=1.0):
    return (f'<g transform="translate({x} {y}) scale({s})" stroke="{O}" stroke-width="6" stroke-linejoin="round">'
            f'<rect x="-12" y="-40" width="24" height="40" fill="#8a5a33"/>'
            f'<path d="M0 -230 L70 -110 H40 L90 -40 H-90 L-40 -110 H-70 Z" fill="#2f8f5a"/>'
            f'<path d="M0 -230 L30 -180 Q0 -170 -30 -180 Z M-58 -112 Q0 -95 58 -112 L50 -100 Q0 -85 -50 -100 Z" fill="#ffffff" stroke-width="4"/></g>')

S["bg-snow"] = wrap(f"""
<g {G}><path d="M-20 300 Q250 80 600 230 Q900 340 1250 140 Q1450 60 1620 200 V300 Z" fill="#eaf6ff"/>
<path d="M-20 300 Q400 190 800 270 Q1200 330 1620 260 V300 Z" fill="#ffffff"/></g>
{pine(130, 280, 1.0)}{pine(300, 290, 0.75)}{pine(1300, 285, 0.95)}{pine(1480, 290, 0.7)}
""", "0 0 1600 300")

def palm(x, y, s=1.0):
    fr = "".join(f'<path d="M0 -250 Q{dx * 0.6} {-300 + dy} {dx} {-250 + dy * 2}" fill="none" stroke="{O}" stroke-width="30" stroke-linecap="round"/>'
                 f'<path d="M0 -250 Q{dx * 0.6} {-300 + dy} {dx} {-250 + dy * 2}" fill="none" stroke="#3fa34d" stroke-width="18" stroke-linecap="round"/>'
                 for dx, dy in [(-120, 30), (120, 30), (-90, -10), (90, -10), (0, -25)])
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-12 0 Q-20 -130 0 -250 Q10 -130 14 0 Z" fill="#b07a46" stroke="{O}" stroke-width="6"/>{fr}'
            f'<circle cx="-10" cy="-240" r="13" fill="#8a5a33" stroke="{O}" stroke-width="4"/><circle cx="12" cy="-236" r="13" fill="#8a5a33" stroke="{O}" stroke-width="4"/></g>')

S["bg-jungle"] = wrap(f"""
<g {G}><path d="M-20 300 Q300 90 650 230 Q950 330 1300 130 Q1480 60 1620 160 V300 Z" fill="#6cc56f"/>
<path d="M-20 300 Q450 180 850 260 Q1250 320 1620 240 V300 Z" fill="#4caf50"/></g>
{palm(150, 300, 0.95)}{palm(1430, 300, 1.05)}{palm(1290, 300, 0.7)}
""", "0 0 1600 300")

if __name__ == "__main__":
    out = sys.argv[1]
    os.makedirs(out, exist_ok=True)
    for n, s in S.items():
        open(os.path.join(out, f"scene-{n}.svg"), "w").write(s)
    print(len(S), "scene files")
