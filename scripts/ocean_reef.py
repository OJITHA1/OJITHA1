#!/usr/bin/env python3
"""
Ocean Reef — turns a GitHub contribution calendar into an animated deep-sea SVG.
Your commits become a glowing coral reef; a little school of fish dives through
it and nibbles every contribution, then the reef grows back.

Usage:
  GITHUB_TOKEN=... python3 scripts/ocean_reef.py --user OJITHA1 --out dist/ocean-reef.svg
  python3 scripts/ocean_reef.py --demo --out dist/ocean-reef.svg      # fake data, no network
No third-party packages needed.
"""
import argparse, datetime as dt, json, math, os, random, re, sys, urllib.request

W = 900
CELL, GAP = 12, 3.5
STEP = CELL + GAP
GRID_X, GRID_Y = 40, 66
LEVELS = {"NONE": 0, "FIRST_QUARTILE": 1, "SECOND_QUARTILE": 2, "THIRD_QUARTILE": 3, "FOURTH_QUARTILE": 4}
COLORS = ["#0c2438", "#0f5a70", "#14899a", "#22c3b8", "#6dfbe0"]
SPEED = 230  # px per second along the fish path


# ---------------------------------------------------------------- data
def fetch_graphql(user, token):
    q = """query($login:String!){user(login:$login){contributionsCollection{contributionCalendar{
      totalContributions weeks{contributionDays{date contributionCount contributionLevel}}}}}}"""
    req = urllib.request.Request(
        "https://api.github.com/graphql",
        data=json.dumps({"query": q, "variables": {"login": user}}).encode(),
        headers={"Authorization": f"bearer {token}", "Content-Type": "application/json", "User-Agent": "ocean-reef"},
    )
    cal = json.load(urllib.request.urlopen(req, timeout=30))["data"]["user"]["contributionsCollection"]["contributionCalendar"]
    weeks = [[(d["date"], d["contributionCount"], LEVELS[d["contributionLevel"]]) for d in w["contributionDays"]] for w in cal["weeks"]]
    return weeks, cal["totalContributions"]


def fetch_html(user):
    req = urllib.request.Request(f"https://github.com/users/{user}/contributions", headers={"User-Agent": "ocean-reef"})
    html = urllib.request.urlopen(req, timeout=30).read().decode()
    days = {}
    for m in re.finditer(r'<td[^>]*data-date="([\d-]+)"[^>]*data-level="(\d)"[^>]*>', html):
        days[m.group(1)] = int(m.group(2))
    total_m = re.search(r'([\d,]+)\s+contributions?\s+in the last year', html)
    total = int(total_m.group(1).replace(",", "")) if total_m else sum(1 for v in days.values() if v)
    return group_weeks({d: (0, lvl) for d, lvl in days.items()}), total


def group_weeks(days):
    weeks, cur = [], []
    for date in sorted(days):
        wd = (dt.date.fromisoformat(date).weekday() + 1) % 7  # Sunday = 0
        if wd == 0 and cur:
            weeks.append(cur); cur = []
        cnt, lvl = days[date]
        cur.append((date, cnt, lvl))
    if cur:
        weeks.append(cur)
    return weeks


def demo_data():
    random.seed(4)
    end = dt.date.today()
    start = end - dt.timedelta(days=364 + (end.weekday() + 1) % 7)
    days, total = {}, 0
    for i in range((end - start).days + 1):
        d = start + dt.timedelta(days=i)
        busy = 0.35 + 0.35 * math.sin(i / 23) + (0.2 if d.weekday() < 5 else -0.2)
        c = max(0, int(random.gauss(busy * 6, 3))) if random.random() < busy + 0.25 else 0
        lvl = 0 if c == 0 else min(4, 1 + c // 3)
        days[d.isoformat()] = (c, lvl); total += c
    return group_weeks(days), total


# ---------------------------------------------------------------- geometry
def catmull_rom(pts):
    """Smooth path through every point. Returns list of cubic segments (p0, c1, c2, p1)."""
    segs = []
    for i in range(len(pts) - 1):
        p0 = pts[i - 1] if i else pts[i]
        p1, p2 = pts[i], pts[i + 1]
        p3 = pts[i + 2] if i + 2 < len(pts) else p2
        c1 = (p1[0] + (p2[0] - p0[0]) / 6, p1[1] + (p2[1] - p0[1]) / 6)
        c2 = (p2[0] - (p3[0] - p1[0]) / 6, p2[1] - (p3[1] - p1[1]) / 6)
        segs.append((p1, c1, c2, p2))
    return segs


def bez_len(seg, n=30):
    (x0, y0), (x1, y1), (x2, y2), (x3, y3) = seg
    L, px, py = 0.0, x0, y0
    for k in range(1, n + 1):
        t = k / n; u = 1 - t
        x = u**3 * x0 + 3 * u * u * t * x1 + 3 * u * t * t * x2 + t**3 * x3
        y = u**3 * y0 + 3 * u * u * t * y1 + 3 * u * t * t * y2 + t**3 * y3
        L += math.hypot(x - px, y - py); px, py = x, y
    return L


def fish(scale, body1, body2, stripe, tail_dur):
    return f'''<g transform="scale({scale})">
  <g class="tail" style="animation-duration:{tail_dur}s"><path d="M-20,0 L-38,-14 Q-31,0 -38,14 Z" fill="{body2}"/></g>
  <path d="M-2,-11 Q7,-24 16,-10 Z" fill="{body2}"/>
  <path d="M32,0 C20,-17 -12,-17 -23,0 C-12,17 20,17 32,0 Z" fill="{body1}"/>
  <path d="M4,-12 Q-2,0 4,12" stroke="{stripe}" stroke-width="3" fill="none" opacity=".8"/>
  <circle cx="21" cy="-3" r="3.4" fill="#fff"/><circle cx="22" cy="-3" r="1.7" fill="#06121f"/></g>'''


# ---------------------------------------------------------------- render
def render(weeks, total, user):
    weeks = weeks[-53:]
    ncols = len(weeks)
    grid_w = ncols * STEP - GAP
    gx = (W - grid_w) / 2
    H = GRID_Y + 7 * STEP + 44

    cells, targets = [], []
    for c, week in enumerate(weeks):
        col_targets = []
        for date, cnt, lvl in week:
            r = (dt.date.fromisoformat(date).weekday() + 1) % 7
            x, y = gx + c * STEP, GRID_Y + r * STEP
            cells.append((x, y, lvl, date, cnt))
            if lvl > 0:
                col_targets.append((x + CELL / 2, y + CELL / 2, len(cells) - 1))
        if c % 2:
            col_targets.reverse()  # serpentine: dive down one column, swim up the next
        targets += col_targets

    # fish route: enter from the left, visit every contribution, exit right
    mid = GRID_Y + 3 * STEP + CELL / 2
    pts = [(-90, mid - 30), (gx - 30, mid)] + [(x, y) for x, y, _ in targets] + [(gx + grid_w + 30, mid), (W + 90, mid - 30)]
    segs = catmull_rom(pts)
    lens = [bez_len(s) for s in segs]
    total_len = sum(lens)
    dur = max(14.0, min(60.0, total_len / SPEED))
    cum = [0.0]
    for L in lens:
        cum.append(cum[-1] + L)
    eat_time = {}
    for i, (_, _, idx) in enumerate(targets):
        eat_time[idx] = cum[i + 2] / total_len * dur  # point i+2 in pts

    d = f"M{pts[0][0]:.1f},{pts[0][1]:.1f} " + " ".join(
        f"C{c1[0]:.1f},{c1[1]:.1f} {c2[0]:.1f},{c2[1]:.1f} {p1[0]:.1f},{p1[1]:.1f}" for _, c1, c2, p1 in segs)

    o = []
    a = o.append
    a(f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H:.0f}" width="{W}" height="{H:.0f}" role="img" aria-label="{user}'s contributions as an animated coral reef">
<title>{user} — {total} contributions in the last year</title>
<defs>
  <linearGradient id="deep" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#062c4b"/><stop offset="1" stop-color="#020b16"/></linearGradient>
  <linearGradient id="f1" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ffb347"/><stop offset="1" stop-color="#ff6a3d"/></linearGradient>
  <linearGradient id="f2" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#7af0ff"/><stop offset="1" stop-color="#1f8fff"/></linearGradient>
  <filter id="glow" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="2.2" result="b"/>
    <feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>
  <clipPath id="frame"><rect width="{W}" height="{H:.0f}" rx="16"/></clipPath>
</defs>
<style>
  .tail{{transform-origin:-20px 0;animation:wag .3s ease-in-out infinite alternate}}
  @keyframes wag{{from{{transform:rotate(-18deg)}}to{{transform:rotate(18deg)}}}}
  .c{{transform-box:fill-box;transform-origin:center;animation:eat {dur:.2f}s linear infinite both}}
  @keyframes eat{{0%{{transform:scale(1);fill-opacity:1}}1.2%{{transform:scale(1.5);fill-opacity:1}}
    3%{{transform:scale(.15);fill-opacity:.1}}62%{{transform:scale(.15);fill-opacity:.1}}
    72%{{transform:scale(1.15);fill-opacity:1}}76%,100%{{transform:scale(1);fill-opacity:1}}}}
  .p{{opacity:0;animation:pop {dur:.2f}s linear infinite both}}
  @keyframes pop{{0%{{opacity:0;transform:translate(0,0) scale(.4)}}1.5%{{opacity:.9;transform:translate(0,-6px) scale(1)}}
    8%{{opacity:0;transform:translate(4px,-40px) scale(1.4)}}100%{{opacity:0}}}}
  .bub{{animation:rise linear infinite;opacity:0}}
  @keyframes rise{{0%{{transform:translate(0,0);opacity:0}}15%{{opacity:.6}}100%{{transform:translate(8px,-{H:.0f}px);opacity:0}}}}
  .ray{{transform-box:fill-box;transform-origin:50% 0;animation:sway 8s ease-in-out infinite alternate}}
  @keyframes sway{{from{{transform:rotate(-5deg);opacity:.05}}to{{transform:rotate(5deg);opacity:.16}}}}
  @media (prefers-reduced-motion:reduce){{*{{animation:none!important}}}}
</style>
<g clip-path="url(#frame)">
<rect width="{W}" height="{H:.0f}" fill="url(#deep)"/>''')
    for i, x in enumerate([120, 330, 520, 720]):
        a(f'<polygon class="ray" style="animation-delay:-{i*2.1}s" points="{x},0 {x+50},0 {x+150},{H:.0f} {x-70},{H:.0f}" fill="#bff4ff"/>')

    mono = "'SF Mono','Fira Code','JetBrains Mono',Consolas,'Liberation Mono',monospace"
    a(f'<text x="{gx:.0f}" y="30" font-family="{mono}" font-size="14" fill="#5ff2d8">~/reef $ git log --since="1 year" | fish</text>')
    a(f'<text x="{gx + grid_w:.0f}" y="30" text-anchor="end" font-family="{mono}" font-size="14" fill="#bdefff">'
      f'<tspan font-weight="700" fill="#ffffff">{total:,}</tspan> contributions in the last year</text>')

    # month labels
    seen = set()
    for c, week in enumerate(weeks):
        m = dt.date.fromisoformat(week[0][0])
        if m.day <= 7 and m.month not in seen and c < ncols - 2:
            seen.add(m.month)
            a(f'<text x="{gx + c*STEP:.1f}" y="{GRID_Y-10}" font-family="{mono}" font-size="10" fill="#5d8fa8">{m.strftime("%b")}</text>')

    # reef cells
    a('<g>')
    for idx, (x, y, lvl, date, cnt) in enumerate(cells):
        base = f'x="{x:.1f}" y="{y:.1f}" width="{CELL}" height="{CELL}" rx="3"'
        if lvl == 0:
            a(f'<rect {base} fill="{COLORS[0]}" stroke="#123650" stroke-width=".6"/>')
        else:
            glow = ' filter="url(#glow)"' if lvl >= 3 else ""
            a(f'<rect {base} fill="{COLORS[0]}"/>'
              f'<rect class="c" style="animation-delay:{eat_time[idx]:.2f}s" {base} fill="{COLORS[lvl]}"{glow}/>')
    a('</g>')

    # bubbles that pop out of each eaten cell
    a('<g fill="none" stroke="#e6fbff" stroke-width="1">')
    for idx, t in eat_time.items():
        x, y, lvl, *_ = cells[idx]
        a(f'<circle class="p" style="animation-delay:{t:.2f}s" cx="{x + CELL/2:.1f}" cy="{y:.1f}" r="{1.5 + lvl*0.6:.1f}"/>')
    a('</g>')

    # ambient bubbles
    rnd = random.Random(len(targets))
    for _ in range(14):
        a(f'<circle class="bub" style="animation-duration:{rnd.uniform(6,11):.1f}s;animation-delay:-{rnd.uniform(0,11):.1f}s" '
          f'cx="{rnd.uniform(10, W-10):.0f}" cy="{H:.0f}" r="{rnd.uniform(1.2,3.5):.1f}" fill="#e6fbff" fill-opacity=".1" stroke="#e6fbff" stroke-width=".8"/>')

    # the school: a leader and two followers trailing it on the same route (negative begin = time already elapsed)
    school = [(0.0, 0.42, "url(#f1)", "#ff6a3d", "#ffe2b8"), (0.45, 0.3, "url(#f2)", "#1f8fff", "#d9fbff"), (0.8, 0.26, "url(#f2)", "#1f8fff", "#d9fbff")]
    for lag, sc, b1, b2, st in reversed(school):
        a(f'<g><animateMotion dur="{dur:.2f}s" begin="{-(dur - lag) if lag else 0:.2f}s" repeatCount="indefinite" rotate="auto" path="{d}"/>'
          f'{fish(sc, b1, b2, st, 0.22 + lag*0.05)}</g>')
    # bubble trail behind the leader
    for k in range(5):
        a(f'<circle r="{1.2 + k*0.4:.1f}" fill="none" stroke="#e6fbff" stroke-width=".9" opacity=".55">'
          f'<animateMotion dur="{dur:.2f}s" begin="{-(dur - 0.15 - k*0.12):.2f}s" repeatCount="indefinite" path="{d}"/>'
          f'<animate attributeName="opacity" values=".6;0" dur="{0.6 + k*0.1:.1f}s" repeatCount="indefinite"/></circle>')

    # legend
    ly = H - 16
    a(f'<text x="{gx + grid_w - 128:.0f}" y="{ly:.0f}" text-anchor="end" font-family="{mono}" font-size="10" fill="#5d8fa8">less</text>')
    for k in range(5):
        a(f'<rect x="{gx + grid_w - 122 + k*16:.0f}" y="{ly-9:.0f}" width="10" height="10" rx="2.5" fill="{COLORS[k]}"/>')
    a(f'<text x="{gx + grid_w - 36:.0f}" y="{ly:.0f}" font-family="{mono}" font-size="10" fill="#5d8fa8">more</text>')
    a(f'<text x="{gx:.0f}" y="{ly:.0f}" font-family="{mono}" font-size="10" fill="#5d8fa8">updated {dt.date.today():%d %b %Y} · github.com/{user}</text>')
    a(f'<rect width="{W}" height="{H:.0f}" rx="16" fill="none" stroke="#2fd6ff" stroke-opacity=".25" stroke-width="2"/>')
    a('</g></svg>')
    return "\n".join(o)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--user", default=os.environ.get("GITHUB_REPOSITORY_OWNER", "OJITHA1"))
    ap.add_argument("--out", default="dist/ocean-reef.svg")
    ap.add_argument("--demo", action="store_true")
    args = ap.parse_args()

    if args.demo:
        weeks, total = demo_data()
    else:
        token = os.environ.get("GITHUB_TOKEN")
        try:
            if not token:
                raise RuntimeError("no GITHUB_TOKEN")
            weeks, total = fetch_graphql(args.user, token)
        except Exception as e:
            print(f"GraphQL failed ({e}); falling back to the public contributions page", file=sys.stderr)
            weeks, total = fetch_html(args.user)

    svg = render(weeks, total, args.user)
    os.makedirs(os.path.dirname(args.out) or ".", exist_ok=True)
    with open(args.out, "w") as f:
        f.write(svg)
    print(f"wrote {args.out} ({len(svg)//1024} KB, {total} contributions)")


if __name__ == "__main__":
    main()
