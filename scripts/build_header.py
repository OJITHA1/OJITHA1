"""Builds assets/ocean-header.svg — animated deep-ocean hero for the GitHub profile."""
import random

random.seed(7)
W, H = 900, 300
out = []
a = out.append

PALETTES = {
    "orange": ("#ffb347", "#ff6a3d", "#ffe2b8"),
    "cyan": ("#7af0ff", "#1f8fff", "#d9fbff"),
    "pink": ("#ff9ad5", "#a14dff", "#ffe0f4"),
    "gold": ("#fff27a", "#ffb800", "#fff9d6"),
}


def fish(pid, x, y, scale, colors, tail_speed=0.45, flip=False):
    """Fish pointing right, centred at origin, ~70px long at scale 1."""
    c1, c2, c3 = colors
    sx = -scale if flip else scale
    return f'''
<g transform="translate({x},{y}) scale({sx},{scale})">
  <defs><linearGradient id="g{pid}" x1="0" y1="0" x2="0" y2="1">
    <stop offset="0" stop-color="{c1}"/><stop offset="1" stop-color="{c2}"/></linearGradient></defs>
  <g class="tail" style="animation-duration:{tail_speed}s">
    <path d="M-20,0 L-38,-14 Q-31,0 -38,14 Z" fill="{c2}"/></g>
  <path d="M-2,-11 Q7,-24 16,-10 Z" fill="{c2}" opacity=".9"/>
  <path d="M32,0 C20,-17 -12,-17 -23,0 C-12,17 20,17 32,0 Z" fill="url(#g{pid})"/>
  <path d="M4,-12 Q-2,0 4,12" stroke="{c3}" stroke-width="3" fill="none" opacity=".75"/>
  <path d="M6,4 Q0,12 -6,8" stroke="{c2}" stroke-width="2.5" fill="none" opacity=".8"/>
  <circle cx="21" cy="-3" r="3.4" fill="#fff"/><circle cx="22" cy="-3" r="1.7" fill="#06121f"/>
</g>'''


a(f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="Desindu Ojitha Samarakoon — DevOps and infrastructure engineer">
<title>Desindu Ojitha Samarakoon — DevOps · Cloud &amp; Infrastructure</title>
<defs>
  <linearGradient id="sea" x1="0" y1="0" x2="0" y2="1">
    <stop offset="0" stop-color="#0a4c7a"/><stop offset=".45" stop-color="#05294a"/><stop offset="1" stop-color="#020c18"/></linearGradient>
  <radialGradient id="glow" cx=".5" cy=".42" r=".55">
    <stop offset="0" stop-color="#2fd6ff" stop-opacity=".22"/><stop offset="1" stop-color="#2fd6ff" stop-opacity="0"/></radialGradient>
  <linearGradient id="ray" x1="0" y1="0" x2="0" y2="1">
    <stop offset="0" stop-color="#bff4ff" stop-opacity=".55"/><stop offset="1" stop-color="#bff4ff" stop-opacity="0"/></linearGradient>
  <linearGradient id="name" y1="0" y2="0" gradientUnits="userSpaceOnUse" x1="150" x2="750">
    <stop offset="0" stop-color="#7af0ff"/><stop offset=".35" stop-color="#ffffff"/><stop offset=".5" stop-color="#5ff2d8"/>
    <stop offset=".7" stop-color="#ffffff"/><stop offset="1" stop-color="#7af0ff"/>
    <animateTransform attributeName="gradientTransform" type="translate" values="-600 0;600 0" dur="6s" repeatCount="indefinite"/>
  </linearGradient>
  <linearGradient id="jelly" x1="0" y1="0" x2="0" y2="1">
    <stop offset="0" stop-color="#ffb3ec" stop-opacity=".95"/><stop offset="1" stop-color="#b76cff" stop-opacity=".55"/></linearGradient>
  <filter id="soft" x="-20%" y="-20%" width="140%" height="140%"><feGaussianBlur stdDeviation="1.4"/></filter>
  <filter id="textglow" x="-10%" y="-40%" width="120%" height="180%">
    <feGaussianBlur in="SourceAlpha" stdDeviation="6" result="b"/>
    <feFlood flood-color="#2fd6ff" flood-opacity=".55"/><feComposite in2="b" operator="in" result="g"/>
    <feMerge><feMergeNode in="g"/><feMergeNode in="SourceGraphic"/></feMerge></filter>
  <clipPath id="frame"><rect width="{W}" height="{H}" rx="18"/></clipPath>
</defs>
<style>
  .tail{{transform-box:view-box;transform-origin:-20px 0;animation:wag .45s ease-in-out infinite alternate}}
  @keyframes wag{{from{{transform:rotate(-16deg)}}to{{transform:rotate(16deg)}}}}
  .rayg{{transform-box:fill-box;transform-origin:50% 0;animation:sway 9s ease-in-out infinite alternate}}
  @keyframes sway{{from{{transform:rotate(-4deg)}}to{{transform:rotate(4deg)}}}}
  .ray{{animation:shine 5s ease-in-out infinite alternate}}
  @keyframes shine{{from{{opacity:.05}}to{{opacity:.2}}}}
  .wave{{animation:drift 7s linear infinite}}
  @keyframes drift{{from{{transform:translateX(0)}}to{{transform:translateX(-200px)}}}}
  .swimR{{animation:swimR linear infinite}}
  @keyframes swimR{{from{{transform:translateX(-160px)}}to{{transform:translateX({W + 160}px)}}}}
  .swimL{{animation:swimL linear infinite}}
  @keyframes swimL{{from{{transform:translateX({W + 160}px)}}to{{transform:translateX(-160px)}}}}
  .bob{{animation:bob 2.6s ease-in-out infinite alternate}}
  @keyframes bob{{from{{transform:translateY(-6px)}}to{{transform:translateY(6px)}}}}
  .bub{{animation:rise linear infinite;opacity:0}}
  @keyframes rise{{0%{{transform:translate(0,0);opacity:0}}10%{{opacity:.8}}50%{{transform:translate(6px,-150px)}}
    90%{{opacity:.6}}100%{{transform:translate(-4px,-300px);opacity:0}}}}
  .weed{{transform-box:fill-box;transform-origin:50% 100%;animation:weed ease-in-out infinite alternate}}
  @keyframes weed{{from{{transform:rotate(-7deg) skewX(-4deg)}}to{{transform:rotate(7deg) skewX(4deg)}}}}
  .jelly{{animation:jdrift 11s ease-in-out infinite alternate}}
  @keyframes jdrift{{from{{transform:translate(0,30px)}}to{{transform:translate(-30px,-40px)}}}}
  .bell{{transform-box:fill-box;transform-origin:50% 100%;animation:pulse 1.6s ease-in-out infinite}}
  @keyframes pulse{{0%,100%{{transform:scale(1,1)}}45%{{transform:scale(.82,1.12)}}}}
  .tent{{animation:tent 1.6s ease-in-out infinite}}
  @keyframes tent{{0%,100%{{transform:skewX(-8deg)}}50%{{transform:skewX(8deg)}}}}
  .role{{opacity:0;animation:role 16s infinite}}
  @keyframes role{{0%{{opacity:0;transform:translateY(8px)}}3%,22%{{opacity:1;transform:translateY(0)}}25%,100%{{opacity:0;transform:translateY(-8px)}}}}
  .cursor{{animation:blink 1s steps(1) infinite}}
  @keyframes blink{{50%{{opacity:0}}}}
  .mote{{animation:mote ease-in-out infinite alternate}}
  @keyframes mote{{from{{transform:translate(0,0)}}to{{transform:translate(14px,-10px)}}}}
  .ripple{{transform-box:fill-box;transform-origin:center;animation:ripple 10s linear infinite;opacity:0}}
  @keyframes ripple{{0%,8%{{opacity:0;transform:scale(.2)}}10%{{opacity:.9;transform:scale(.4)}}20%{{opacity:0;transform:scale(2.2)}}100%{{opacity:0}}}}
  @media (prefers-reduced-motion:reduce){{*{{animation:none!important}}}}
</style>
<g clip-path="url(#frame)">
<rect width="{W}" height="{H}" fill="url(#sea)"/>
<rect width="{W}" height="{H}" fill="url(#glow)"/>
''')

# light rays
a('<g>')
for i, (x, w) in enumerate([(90, 60), (230, 40), (400, 80), (560, 45), (720, 70), (840, 35)]):
    a(f'<g class="rayg" style="animation-delay:-{i*1.7}s"><polygon class="ray" style="animation-delay:-{i*1.1}s" '
      f'points="{x},0 {x+w},0 {x+w*2.6+40},{H} {x-w*0.8-30},{H}" fill="url(#ray)"/></g>')
a('</g>')

# surface waves
a('<g class="wave">')
d = "M0,0 " + " ".join(f"Q{x+25},{14 if (x//50)%2==0 else 4} {x+50},8" for x in range(0, W + 250, 50)) + f" L{W+250},0 Z"
a(f'<path d="{d}" fill="#bff4ff" opacity=".18"/></g>')

# drifting plankton motes
for _ in range(40):
    x, y = random.uniform(0, W), random.uniform(20, H - 30)
    a(f'<circle class="mote" style="animation-duration:{random.uniform(3,7):.1f}s;animation-delay:-{random.uniform(0,6):.1f}s" '
      f'cx="{x:.0f}" cy="{y:.0f}" r="{random.uniform(.6,1.6):.1f}" fill="#bff4ff" opacity="{random.uniform(.2,.6):.2f}"/>')

# far, dim silhouettes
for i, (y, dur, s, direction) in enumerate([(70, 38, .35, "R"), (205, 44, .3, "L"), (240, 50, .28, "R"), (130, 47, .32, "L")]):
    a(f'<g class="swim{direction}" style="animation-duration:{dur}s;animation-delay:-{i*9}s" opacity=".22" filter="url(#soft)">'
      f'{fish(f"far{i}", 0, y, s, ("#0f6a96", "#0a4a70", "#2a8ab8"), 0.7, flip=direction == "L")}</g>')

# jellyfish
def jellyfish(x, y, s, delay):
    tents = "".join(f'<path class="tent" style="animation-delay:-{k*0.2}s" d="M{tx},0 q-5,14 0,26 q5,12 0,24" stroke="#ffc4f0" stroke-width="1.6" fill="none" opacity=".7"/>'
                    for k, tx in enumerate([-12, -5, 2, 9]))
    return (f'<g class="jelly" style="animation-delay:-{delay}s"><g transform="translate({x},{y}) scale({s})">'
            f'<g transform="translate(0,4)">{tents}</g>'
            f'<path class="bell" d="M-20,4 C-22,-26 22,-26 20,4 Q10,0 0,5 Q-10,0 -20,4 Z" fill="url(#jelly)"/>'
            f'<ellipse cx="-6" cy="-10" rx="5" ry="3" fill="#fff" opacity=".45"/></g></g>')
a(jellyfish(805, 95, 1.0, 0))
a(jellyfish(72, 170, 0.7, 5))

# ---- swimming fish (in front) ----
swimmers = [
    ("a", 52, 16, .62, "orange", "R", 0.40),
    ("b", 205, 21, .5, "cyan", "L", 0.35),
    ("c", 232, 13, .72, "gold", "R", 0.30),
    ("d", 34, 24, .42, "pink", "L", 0.38),
]
for pid, y, dur, s, pal, direction, ts in swimmers:
    a(f'<g class="swim{direction}" style="animation-duration:{dur}s;animation-delay:-{random.uniform(0,dur):.1f}s">'
      f'<g class="bob" style="animation-delay:-{random.uniform(0,2):.1f}s">{fish(pid, 0, y, s, PALETTES[pal], ts, flip=direction == "L")}</g></g>')

# small school moving left
school = "".join(
    f'<g class="bob" style="animation-delay:-{k*0.37:.2f}s;animation-duration:{2+k*0.2:.1f}s">{fish(f"s{k}", dx, dy, .26, PALETTES["cyan"], 0.25, flip=True)}</g>'
    for k, (dx, dy) in enumerate([(0, 0), (22, -12), (26, 12), (46, -2), (50, 20), (70, -16), (74, 8)])
)
a(f'<g class="swimL" style="animation-duration:18s;animation-delay:-11s"><g transform="translate(0,262)">{school}</g></g>')

# ---- the diving fish: splashes in from the surface, dives deep, swims off ----
dive = "M 70,-60 C 120,-30 150,-5 170,20 C 215,80 230,150 330,215 S 560,290 700,250 S 860,170 990,150"
a(f'''<ellipse class="ripple" cx="165" cy="6" rx="26" ry="5" fill="none" stroke="#e6fbff" stroke-width="2"/>
<g>
  <animateMotion dur="10s" repeatCount="indefinite" rotate="auto" path="{dive}" keyPoints="0;1" keyTimes="0;1" calcMode="spline" keySplines=".3 0 .5 1"/>
  {fish("dive", 0, 0, .78, PALETTES["orange"], 0.22)}
</g>''')
for k in range(6):
    a(f'<circle r="{2+k%3}" fill="none" stroke="#e6fbff" stroke-width="1" opacity="0">'
      f'<animateMotion dur="10s" begin="-{k*0.12:.2f}s" repeatCount="indefinite" path="{dive}" keyPoints="0;1" keyTimes="0;1" calcMode="spline" keySplines=".3 0 .5 1"/>'
      f'<animate attributeName="opacity" values="0;0;.7;0" keyTimes="0;.1;.2;.5" dur="10s" begin="-{k*0.12:.2f}s" repeatCount="indefinite"/>'
      f'<animateTransform attributeName="transform" type="translate" values="0 0;{-8+k*3} -{20+k*6}" dur="1.2s" repeatCount="indefinite" additive="sum"/></circle>')

# ---- headline text ----
a(f'''<g font-family="'SF Mono','Fira Code','JetBrains Mono',Consolas,'Liberation Mono',monospace" text-anchor="middle">
  <text x="450" y="70" font-size="15" fill="#5ff2d8">~/ocean $ whoami<tspan class="cursor" fill="#5ff2d8"> ▍</tspan></text>
</g>
<g filter="url(#textglow)" text-anchor="middle" font-family="'Segoe UI',Inter,'Helvetica Neue',Arial,sans-serif">
  <text x="450" y="118" font-size="40" font-weight="800" letter-spacing="3" fill="url(#name)">DESINDU OJITHA SAMARAKOON</text>
  <text x="450" y="150" font-size="17" font-weight="600" letter-spacing="2" fill="#bdefff">DevOps  ·  Cloud &amp; Infrastructure  ·  Full-Stack Builder</text>
</g>
<g font-family="'SF Mono','Fira Code','JetBrains Mono',Consolas,'Liberation Mono',monospace" font-size="14" text-anchor="middle" fill="#9fe7ff">''')
roles = [
    "&gt; IT Infrastructure &amp; Systems @ Kelani Cables PLC",
    "&gt; Co-founder @ Quintolink",
    "&gt; President · IET On Campus SLIIT",
    "&gt; Teaching DevOps on IT Today",
]
for i, r in enumerate(roles):
    a(f'<text class="role" style="animation-delay:{i*4}s" x="450" y="186">{r}</text>')
a('</g>')


# ---- sea floor ----
a(f'<path d="M0,{H-22} Q90,{H-34} 180,{H-24} T360,{H-26} T540,{H-20} T720,{H-30} T{W},{H-22} V{H} H0 Z" fill="#0d2f45"/>')
a(f'<path d="M0,{H-12} Q120,{H-20} 240,{H-12} T480,{H-13} T720,{H-10} T{W},{H-14} V{H} H0 Z" fill="#123f58"/>')
# rocks & coral
for x, r in [(140, 9), (152, 6), (610, 11), (626, 7), (860, 8)]:
    a(f'<ellipse cx="{x}" cy="{H-18}" rx="{r*1.4}" ry="{r}" fill="#0a2536"/>')
for x, col in [(300, "#ff6a8a"), (520, "#ffb347"), (760, "#b76cff")]:
    a(f'<g transform="translate({x},{H-18})" fill="none" stroke="{col}" stroke-width="4" stroke-linecap="round" opacity=".85">'
      f'<path d="M0,0 V-26 M0,-12 L-10,-22 M0,-16 L9,-28 M-10,-22 V-30 M9,-28 L14,-34"/></g>')
# seaweed
for i, x in enumerate([24, 48, 112, 196, 258, 352, 440, 470, 584, 668, 702, 792, 830, 880]):
    h = random.randint(34, 70)
    col = random.choice(["#1fb5a0", "#17917f", "#2fd18f", "#118a6b"])
    a(f'<path class="weed" style="animation-duration:{random.uniform(2.4,4):.1f}s;animation-delay:-{random.uniform(0,3):.1f}s" '
      f'd="M{x},{H-14} C{x-8},{H-14-h*0.35} {x+9},{H-14-h*0.65} {x+1},{H-14-h} C{x+5},{H-14-h*0.6} {x-3},{H-14-h*0.3} {x+5},{H-14} Z" fill="{col}" opacity=".9"/>')

# bubbles
for _ in range(22):
    x = random.uniform(20, W - 20)
    a(f'<circle class="bub" style="animation-duration:{random.uniform(5,10):.1f}s;animation-delay:-{random.uniform(0,10):.1f}s" '
      f'cx="{x:.0f}" cy="{H-20}" r="{random.uniform(1.5,4.5):.1f}" fill="#e6fbff" fill-opacity=".12" stroke="#e6fbff" stroke-width=".9"/>')

a(f'<rect width="{W}" height="{H}" rx="18" fill="none" stroke="#2fd6ff" stroke-opacity=".25" stroke-width="2"/>')
a('</g></svg>')

svg = "\n".join(out)
import pathlib, sys
p = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else "assets/ocean-header.svg")  # run from repo root
p.parent.mkdir(parents=True, exist_ok=True)
p.write_text(svg)
print(p, len(svg), "bytes")
