"""Helios Racing. One lap of the last 365 completed UTC days."""
from datetime import timedelta
from math import hypot
from random import Random

LEVELS = ('NONE', 'FIRST_QUARTILE', 'SECOND_QUARTILE', 'THIRD_QUARTILE', 'FOURTH_QUARTILE')
GREEN = ('#202e48', '#117457', '#0da776', '#29dc91', '#89ffb4')
LAP = 12


def grid(weeks, through):
    data = {d['date']: d for w in weeks for d in w['contributionDays']}
    start = through - timedelta(days=364)
    pad = start.isoweekday() % 7
    for i in range(365):
        day = start + timedelta(days=i)
        col, row = divmod(pad+i, 7)
        d = data[day.isoformat()]
        yield day, 72+18*col, 146+18*row, d['contributionCount'], LEVELS.index(d['contributionLevel'])


def lane(cells, outbound):
    # Keep two lanes through dense weeks. Pick up adjacent days in the same sweep.
    groups = {}
    for _, x, y, n, _ in cells:
        if n and (y <= 200) == outbound:
            groups.setdefault(x, []).append(y)
    anchors = {x: (min(ys) if outbound else max(ys)) for x, ys in groups.items()}
    bends = (1, 0, 3, 1, 2, 0, 2, 1) if outbound else (5, 6, 4, 6, 5, 4, 6, 5)
    for col, row in zip((0, 7, 13, 21, 30, 38, 45, 52), bends):
        x = 72+18*col
        if col in (0, 52) or all(abs(x-a) >= 85 for a in anchors):
            anchors.setdefault(x, 146+18*row)
    # Limit the steering angle when successive columns have a big change in height.
    points = []
    for x, y in sorted(anchors.items(), reverse=not outbound):
        if points and abs(points[-1][0]-x) < 50 and x not in (72, 1008):
            continue
        if x in (72, 1008) and points and abs(points[-1][0]-x) < 50:
            points.pop()
        points.append((x, y))
    return points


def route(cells):
    top, bottom = lane(cells, True), lane(cells, False)
    path = ['M%d %d' % top[0]]
    samples = [(*top[0], 0)]

    def curve(a, b, end):
        path.append('C%d %d %d %d %d %d' % (*a, *b, *end))
        start = samples[-1][:2]
        for i in range(1, 61):
            t = i/60
            u = 1-t
            x, y = (u**3*p + 3*u*u*t*q + 3*u*t*t*r + t**3*s
                    for p, q, r, s in zip(start, a, b, end))
            px, py, dist = samples[-1]
            samples.append((x, y, dist+hypot(x-px, y-py)))

    for points, other, reach in ((top, bottom, 52), (bottom, top, -52)):
        for (x, y), (tx, ty) in zip(points, points[1:]):
            mid = (x+tx)//2
            curve((mid, y), (mid, ty), (tx, ty))
        x, y = points[-1]
        curve((x+reach, y), (x+reach, other[0][1]), other[0])
    return ''.join(path)+'Z', samples


CAR = """
<g id="car">
 <ellipse rx="36" ry="16" fill="#020510" opacity=".68"/>
 <path d="M-30-10L-7-14H9L14-9H24V9H14L9 14H-7L-30 10Z" fill="#11111c" stroke="#556080"/>
 <path d="M-21-13V13M19-14L12 0L19 14M22-14L18 0L22 14" fill="none" stroke="#a6b1c3" stroke-width="2"/>
 <g fill="#080914" stroke="#8791ac" stroke-width="1.1">
  <rect x="-27" y="-18" width="14" height="10" rx="3"/><rect x="-27" y="8" width="14" height="10" rx="3"/>
  <rect x="13" y="-17" width="13" height="9" rx="3"/><rect x="13" y="8" width="13" height="9" rx="3"/>
 </g>
 <path d="M-24-16h8m-8 32h8m1-26h-9m0 20h9M16-15h7m0 30h-7" stroke="#ffb744" stroke-width="1.3"/>
 <path d="M-34-15h7v30h-7zM27-16h6l3 16-3 16h-6l2-16z" fill="#ff273a" stroke="#ffdcd7" stroke-width=".9"/>
 <path d="M-32-10V10M31-13L33 0L31 13" fill="none" stroke="#690b2e" stroke-width="2"/>
 <path d="M-28-3L-15-6L-7-12H6L12-6L32-2V2L12 6L6 12H-7L-15 6L-28 3Z" fill="url(#red)" stroke="#ff8851"/>
 <path d="M-16-5L-5-8H7L0-6ZM-16 5L-5 8H7L0 6Z" fill="#730725"/>
 <path d="M-26 0H-7M9 0H30" stroke="#fff6cd" stroke-width="2.4"/>
 <ellipse cx="2" rx="8" ry="5.8" fill="#03091f" stroke="#ffa183"/>
 <circle cx="1" r="4" fill="#ffcb30"/><path d="M3-3V3" stroke="#353251" stroke-width="3"/>
 <path d="M8-6L11 0L8 6" stroke="#ebeef9" fill="none" stroke-width="1.6"/>
 <path d="M-35 0H-40" stroke="#fff7bb" stroke-width="3"/>
</g>"""


def skyline():
    rng = Random(7)
    out = ['<circle cx="544" cy="62" r="111" fill="url(#aura)"/>',
           '<circle cx="544" cy="62" r="44" fill="url(#sun)"/>']
    for i in range(6):
        out.append(f'<path d="M499 {49+7*i}h90" stroke="#322050" stroke-width="{1+i*.52}"/>')
    for i in range(58):
        x, y = rng.randrange(352, 757), rng.randrange(5, 66)
        if abs(x-544) > 46:
            out.append(f'<circle cx="{x}" cy="{y}" r=".9" fill="#ffedff" opacity=".7"/>')
    for x in range(359, 744, 13):
        y = rng.randint(44, 81) + (20 if abs(x-544) < 52 else 0)
        if y < 90:
            out.append(f'<path d="M{x} 91V{y}h12V91" fill="#10142f"/>')
            for j in range(y+5, 88, 7):
                out.append(f'<path d="M{x+3} {j}h7" stroke="#ad8cff" stroke-dasharray="2 3" opacity=".6"/>')
    for x in (455, 621):
        out.append(f'<path d="M{x-9} 91l9-60 9 60" fill="#0d1231" stroke="#eb9ede" stroke-width="2"/>')
        for i in range(1, 6):
            out.append(f'<path d="M{x-14*i} 87L{x} {48-i*3}L{x+14*i} 87" fill="none" stroke="#ffc0d7" opacity=".72"/>')
    out.append('<path d="M340 88H750" stroke="#ff8859" stroke-width="2" stroke-dasharray="4 2"/>')
    return ''.join(out)


def race(weeks, through):
    cells = list(grid(weeks, through))
    path, samples = route(cells)
    length = samples[-1][2]
    total = sum(c[3] for c in cells)
    active = sum(c[3] > 0 for c in cells)
    out = [f"""<g id="race" font-family="Menlo,Consolas,monospace">
<defs>
 <linearGradient id="night" x2="0" y2="1"><stop stop-color="#201641"/><stop offset=".4" stop-color="#090f24"/><stop offset="1" stop-color="#080e21"/></linearGradient>
 <linearGradient id="sun" x2="0" y2="1"><stop stop-color="#fff59e"/><stop offset=".44" stop-color="#ff8938"/><stop offset="1" stop-color="#ff287c"/></linearGradient>
 <radialGradient id="aura"><stop stop-color="#ec3766"/><stop offset="1" stop-color="#dc2586" stop-opacity="0"/></radialGradient>
 <linearGradient id="red" x2="0" y2="1"><stop stop-color="#ff9445"/><stop offset=".35" stop-color="#ff2526"/><stop offset="1" stop-color="#c40023"/></linearGradient>
 <linearGradient id="trim"><stop stop-color="#ff5036"/><stop offset=".49" stop-color="#ff6592"/><stop offset="1" stop-color="#64e5ff"/></linearGradient>
 <pattern id="flag" width="12" height="12" patternUnits="userSpaceOnUse"><rect width="12" height="12" fill="#060e22"/><path d="M0 0h6v6H0zM6 6h6v6H6z" fill="#faf6ff"/></pattern>
 <path id="lap" d="{path}"/>
{CAR}
</defs>
<style>
 .parked {{display:none}}
 @media (prefers-reduced-motion:reduce) {{#race:not(:target) .moving {{display:none}} #race:not(:target) .parked {{display:inline}}}}
</style>
<rect width="1080" height="350" rx="16" fill="url(#night)"/>
{skyline()}
<path d="M24 91H1056" stroke="url(#trim)" stroke-width="2"/>
<g transform="translate(34 23) skewX(-14)">
 <path d="M0 0h7v30H0zM11 0h10v30H11zM25 0h14v30H25z" fill="url(#red)"/>
 <text x="48" y="29" font-family="Arial,Helvetica,sans-serif" font-size="36" font-weight="900" letter-spacing="-1" fill="white">HELIOS <tspan fill="#ff533b">RACING</tspan></text>
</g>
<text x="32" y="76" fill="#e4cdff" font-size="16" letter-spacing="2">MUMBAI STREET GP</text>
<text x="1048" y="45" text-anchor="end" fill="#69ffbb" font-weight="bold" font-size="27">{total} CONTRIBUTIONS</text>
<text x="1048" y="73" text-anchor="end" fill="#e4cdff" font-size="17">{active} ACTIVE DAYS / 365</text>"""]
    add = out.append
    for day, x, y, n, level in cells:
        if day.day == 1 and x < 990:
            add(f'<text x="{x-6}" y="122" font-size="16" fill="#bbc9eb">{day:%b}</text>')
        if not n:
            add(f'<rect x="{x-7}" y="{y-7}" width="14" height="14" rx="3" fill="{GREEN[0]}"/>')
    add('''<g fill="none">
<use href="#lap" stroke="#080d1d" stroke-width="12" opacity=".62"/>
<use href="#lap" stroke="#7389b8" stroke-width="1.6" stroke-dasharray="6 6"/>
</g>''')
    # The arc length at the closest point synchronizes pickups and tyre trails with animateMotion.
    for day, x, y, n, level in cells:
        if not n:
            continue
        _, _, s = min(samples, key=lambda p: hypot(p[0]-x, p[1]-y))
        add(f'<g transform="translate({x} {y})"><title>{day} · {n}</title>')
        add(f'<rect x="-8" y="-8" width="16" height="16" rx="3" fill="{GREEN[level]}" stroke="#91ffca"/>')
        add(f'''<g class="moving" opacity="0">
 <animate attributeName="opacity" begin="{s/length*LAP:.3f}s" dur="{LAP}s" values="1;1;0;0" keyTimes="0;.012;.068;1" repeatCount="indefinite"/>
 <rect x="-8" y="-8" width="16" height="16" rx="3" fill="#d8ffde"/>
 <circle r="9" fill="none" stroke="#64ffb3" stroke-width="2"><animate attributeName="r" begin="{s/length*LAP:.3f}s" dur="{LAP}s" values="9;28;28" keyTimes="0;.068;1" repeatCount="indefinite"/></circle>
</g></g>''')
    x, y, _ = min(samples[:61], key=lambda p: abs(p[0]-108))
    add(f'<rect x="{x-5:.1f}" y="{y-15:.1f}" width="10" height="30" fill="url(#flag)"/>')
    add(f'<use class="parked" href="#car" transform="translate(155 {y:.1f})"/>')
    add('<g class="moving">')
    for width, trail, color, opacity in [(19, 128, '#ff3027', .18), (6, 98, '#ff3926', .85), (3, 69, '#ffba44', 1)]:
        add(f'''<use href="#lap" fill="none" stroke="{color}" opacity="{opacity}" stroke-width="{width}" stroke-linecap="round" stroke-dasharray="{trail} {length-trail:.2f}">
 <animate attributeName="stroke-dashoffset" from="{trail}" to="{trail-length:.2f}" dur="{LAP}s" repeatCount="indefinite"/>
</use>''')
    add(f'''<g>
 <animateMotion dur="{LAP}s" rotate="auto" repeatCount="indefinite"><mpath href="#lap"/></animateMotion>
 <path d="M-28-13h-16m16 26h-16" stroke="#ff6d40" stroke-width="2.4" stroke-linecap="round"/>
 <use href="#car"/>
</g></g>
<path d="M28 292H1052" stroke="#303959"/>
<rect x="32" y="311" width="36" height="24" fill="url(#flag)" transform="skewX(-8) translate(46 0)"/>
<text x="84" y="329" fill="#bfcff2" font-size="17">CONTRIBUTION LAP  /  {through:%d %b %Y} UTC</text>
<text x="833" y="329" fill="#bed0ef" font-size="17">Less</text>''')
    for i, color in enumerate(GREEN):
        add(f'<rect x="{886+i*21}" y="314" width="16" height="16" rx="3" fill="{color}"/>')
    add('<text x="1002" y="329" fill="#bed0ef" font-size="17">More</text></g>')
    return '\n'.join(out)
