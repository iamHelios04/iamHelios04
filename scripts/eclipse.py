"""Draw the Helios banner. Run with --refresh in Actions, or without it for the original art."""
from circuit import race
from datetime import datetime, timedelta, timezone
from html import escape
import json
from math import sin, cos, tau, pi, log2
import os
from pathlib import Path
import random
import sys
from urllib.request import Request, urlopen
from xml.etree import ElementTree

ROOT = Path(__file__).resolve().parents[1]
USER = 'iamHelios04'


def calendar(today, weeks):
    totals = {day['date']: int(day['contributionCount'])
              for week in weeks for day in week['contributionDays']}
    return [totals[(today - timedelta(days=i)).isoformat()] for i in reversed(range(1, 29))]


def contributions(today):
    query = """query($login:String!, $start:DateTime!, $end:DateTime!) {
      user(login:$login) {
        repositories(privacy:PUBLIC, ownerAffiliations:[OWNER]) { totalCount }
        followers { totalCount }
        contributionsCollection(from:$start,to:$end) {
        contributionCalendar { weeks { contributionDays { date contributionCount contributionLevel } } }
      } }
    }"""
    variables = dict(login=USER, start=f'{today-timedelta(days=365)}T00:00:00Z',
                     end=f'{today-timedelta(days=1)}T23:59:59Z')
    req = Request('https://api.github.com/graphql',
                  json.dumps(dict(query=query, variables=variables)).encode(),
                  {'Authorization': 'Bearer ' + os.environ['GH_TOKEN'], 'Content-Type': 'application/json'})
    with urlopen(req, timeout=25) as response:
        data = json.load(response)
    if data.get('errors'):
        raise RuntimeError('Unable to read contribution calendar')
    user = data['data']['user']
    weeks = user['contributionsCollection']['contributionCalendar']['weeks']
    return calendar(today, weeks), int(user['repositories']['totalCount']), int(user['followers']['totalCount']), weeks


def draw(counts=None, through=None):
    rng = random.Random(404)
    caption = 'SURAT, INDIA   /   @iamHelios04'
    if counts is not None:
        caption = f'{sum(counts)} CONTRIBUTIONS   /   28 DAYS TO {through:%d %b %Y}'.upper()
    svg = ['''<svg xmlns="http://www.w3.org/2000/svg" width="1280" height="500" viewBox="0 0 1280 500" role="img" aria-labelledby="title desc">
<title id="title">HELIOS · Suraj Chaudhari</title>
<desc id="desc">Malware analysis and reverse engineering. ''' + escape(caption) + '''</desc>
<defs>
<radialGradient id="glow"><stop stop-color="#ff8034"/><stop offset=".32" stop-color="#fe4d0a"/><stop offset=".5" stop-color="#a1290a" stop-opacity=".55"/><stop offset="1" stop-color="#160d14" stop-opacity="0"/></radialGradient>
<radialGradient id="moon" cx=".34" cy=".38" r=".7"><stop stop-color="#0b0927"/><stop offset=".81" stop-color="#200e38"/><stop offset=".96" stop-color="#33141c"/><stop offset="1" stop-color="#9e3115"/></radialGradient>
<radialGradient id="flash"><stop stop-color="#fff"/><stop offset=".13" stop-color="#fff5ba"/><stop offset=".45" stop-color="#ff8423" stop-opacity=".75"/><stop offset="1" stop-color="#ff4300" stop-opacity="0"/></radialGradient>
<linearGradient id="rim" x2=".85" y2=".5"><stop stop-color="#fffdda"/><stop offset=".36" stop-color="#ffb338"/><stop offset="1" stop-color="#fa5214"/></linearGradient>
<linearGradient id="dusk" x2="0" y2="1"><stop stop-color="#040d27"/><stop offset=".5" stop-color="#241257"/><stop offset=".76" stop-color="#73208a"/><stop offset=".86" stop-color="#ff5479"/><stop offset="1" stop-color="#1b1554"/></linearGradient>
<linearGradient id="rainbow" gradientUnits="userSpaceOnUse" x1="0" x2="565" y1="0" y2="0"><stop stop-color="#3ffde0"/><stop offset=".22" stop-color="#62cbff"/><stop offset=".5" stop-color="#c491ff"/><stop offset=".77" stop-color="#ff70bb"/><stop offset="1" stop-color="#ffbd55"/></linearGradient>
<radialGradient id="ice"><stop stop-color="#006cbe" stop-opacity=".65"/><stop offset="1" stop-color="#0054ad" stop-opacity="0"/></radialGradient>
<radialGradient id="mist"><stop stop-color="#ff478d" stop-opacity=".79"/><stop offset="1" stop-color="#fe2481" stop-opacity="0"/></radialGradient>
<style>
@keyframes breathe { 50% {opacity:.52} }
@keyframes orbit { to {transform:rotate(360deg)} }
@media (prefers-reduced-motion:no-preference) {
 .plasma {animation:orbit 90s linear infinite}
 .light {animation:breathe 5s ease-in-out infinite}
}
</style></defs>
<rect width="1280" height="500" fill="url(#dusk)"/>
<ellipse cx="73" cy="101" rx="653" ry="400" fill="url(#ice)"/>
<ellipse cx="886" cy="382" rx="740" ry="257" fill="url(#mist)"/>
<circle cx="967" cy="200" r="371" fill="url(#glow)"/>''']
    add = svg.append
    for i in range(210):
        x,y = rng.randrange(20,1260),rng.randrange(12,388)
        if 48 < x < 687 and 40 < y < 370:
            continue
        add(f'<circle cx="{x}" cy="{y}" r="{rng.choice([.6,.9,1.5])}" fill="#ffefdb" opacity="{rng.uniform(.16,.8):.2f}"/>')
    add('''<g transform="translate(967 200)" fill="none">
<g transform="rotate(-17)" stroke="#ffc88a">
<ellipse rx="411" ry="52" opacity=".35"/><ellipse rx="450" ry="66" opacity=".16"/>
<circle cx="-345" cy="28" r="4" fill="#ffa855"/>
</g>
<circle r="236" stroke="#fa9368" opacity=".21"/>
<circle r="184" stroke="#ffeebb" stroke-dasharray="1 7" stroke-width="4" opacity=".48"/>
<g class="plasma">''')
    for i in range(44):
        pts = []
        for j in range(97):
            a = j*tau/96
            r = 118 + 6*sin(a*5+i*.08)+4*cos(a*8+i*.2)+2*sin(23*a+i*.6)
            r += (i/44)**2*(16+13*sin(a*9+i*.15)+8*sin(a*13-i*.2))
            pts.append(f'{r*cos(a):.1f},{r*sin(a):.1f}')
        add(f'<polyline points="{" ".join(pts)}" stroke="url(#rim)" opacity="{.58-i*.011:.2f}" stroke-width="1.4"/>')
    add('</g>')
    for i in range(28):
        val = counts[i] if counts is not None else None
        length = 5 if val is None else 2 + min(34, 6*log2(1+val))
        color = ('#6cfff1', '#91cfff', '#ffb2f4', '#ffd899')[i//7] if val else '#da8c77'
        add(f'<path transform="rotate({i*360/28:.2f})" d="M0 -178v{length:.1f}" stroke="{color}" stroke-width="4" stroke-linecap="round"/>')
    add('''<circle r="113" stroke="#ff7e1c" stroke-width="12"/>
<circle r="112" fill="url(#moon)" stroke="url(#rim)" stroke-width="5"/>
<circle r="110" stroke="#ffde9a" stroke-width="1.5"/>
<g transform="translate(-93 -64)" fill="url(#flash)">
<circle r="55" class="light"/><ellipse rx="116" ry="4"/><ellipse rx="3" ry="48"/>
</g>
</g>
<g font-family="Menlo,Consolas,monospace">
<path d="M66 71h34m-17 -17v34M72 60l22 22M72 82l22 -22" stroke="#4cffe9" stroke-width="3"/>
<text x="120" y="80" font-size="32" font-weight="bold" fill="#f5fcff" letter-spacing="4">SURAJ CHAUDHARI</text>
<g transform="translate(74 136)" fill="none" stroke="url(#rainbow)" stroke-width="17">
<path d="M0 0v90M75 0v90M0 44H75M188 8h-78m0 37h67m11 37h-78M226 0v82h70M330 0v90"/>
<circle cx="418" cy="45" r="39" stroke="#ff8ea4"/>
<path d="M549 8h-56a18 18 0 0 0 0 36h35a19 19 0 0 1 0 38h-58" transform="translate(16 0)"/>
</g>
<text x="68" y="285" fill="#ffffff" font-size="29" font-weight="bold">Reverse engineering the engineer</text>
<path d="M68 326h27" stroke="#54ffef" stroke-width="3"/>
<text x="111" y="333" fill="#dddaff" font-size="19">''' + caption + '''</text>
</g>''')
    # Layer the skyline behind a reflective waterfront.
    for layer, tone in enumerate(['#63268b', '#291857', '#090e28']):
        x = -3
        while x < 1280:
            w = rng.randint(10, 30 + 5*layer)
            limit = 68 + int(115 * (abs(x-930) < 390) * min(1, abs(930-x)/280)) if x > 663 else 67
            if 820 < x < 1110:
                limit = 45
            h = rng.randint(14, max(25, limit - 13*layer))
            y = 431 - h
            color = rng.choice(['#60fff3','#57aaff','#e45dff','#ff8fa1','#ffda66'])
            add(f'<path d="M{x} 432V{y}h{w}V432Z" fill="{tone}"/>')
            if h > 52:
                add(f'<path d="M{x+4} {y}v-8h{w-9}v8" fill="{tone}"/>')
                add(f'<path d="M{x+7} {y-6}v-21" stroke="{tone}" stroke-width="2"/><circle class="light" cx="{x+7}" cy="{y-27}" r="2" fill="{color}"/>')
            if layer:
                if rng.random() < .5:
                    add(f'<path d="M{x+1} {y+h//2}V{y}h{w-2}" stroke="{color}" fill="none" stroke-width="2"/>')
                for j in range(y+7,428,8):
                    if rng.random() < .63:
                        add(f'<path d="M{x+5} {j}h{max(2,w-9)}" stroke="{color}" stroke-dasharray="3 3" opacity=".68" stroke-width="2"/>')
            x += w + rng.randint(0,5)
    add('<rect y="431" width="1280" height="69" fill="#080e2a"/><ellipse cx="959" cy="428" rx="361" ry="80" fill="url(#mist)"/>')
    for i in range(260):
        x = rng.randint(0,1260)
        y = rng.randint(432,499)
        c = rng.choice(['#ffbd62','#ff65b5','#ffa276']) if 780<x<1100 else rng.choice(['#52d5ff','#ad75ff','#f070cc'])
        opacity = rng.uniform(.25, .84) * (1-(y-431)/83)
        add(f'<path d="M{x} {y}h{rng.randint(6,64)}" stroke="{c}" stroke-width="2" opacity="{opacity:.2f}"/>')
    add('</svg>')
    return '\n'.join(svg) + '\n'


def telemetry(counts=None, through=None, repos=None, followers=None, weeks=None):
    """The public fallback intentionally contains no invented GitHub metrics."""
    if counts is None:
        return """<svg xmlns="http://www.w3.org/2000/svg" width="1080" height="150" viewBox="0 0 1080 150">
<title>Open the GitHub project index</title>
<rect width="1080" height="150" rx="16" fill="#080e21"/>
<text x="42" y="64" fill="#55ffd4" font-family="monospace" font-size="28">suraj@helios:~$ git log --stat</text>
<text x="42" y="116" fill="#ffce69" font-family="monospace" font-size="26">Browse public repositories →</text>
<path d="M637 76H723L756 33L798 124L838 47L857 76H1030" fill="none" stroke="#39dfff" stroke-width="5"/>
</svg>
"""
    colors = ['#4effdd', '#5cbcff', '#cf89ff', '#ffad5b']
    cells = [(repos,'PUBLIC REPOS'),(followers,'FOLLOWERS'),(sum(counts),'CONTRIBUTIONS'),
             (sum(n>0 for n in counts),'ACTIVE DAYS')]
    out = ['''<svg xmlns="http://www.w3.org/2000/svg" width="1080" height="716" viewBox="0 0 1080 716">
<title>Helios Racing · GitHub activity over 365 days and the last 28 days</title>''',
           race(weeks, through), '''<g transform="translate(0 366)">
<rect width="1080" height="350" rx="16" fill="#080e21"/>
<g font-family="Menlo,Consolas,monospace">
<text x="39" y="48" font-size="22" fill="#81f9ec">GITHUB  /  28 DAYS</text>''',
           f'<text x="1040" y="48" text-anchor="end" font-size="22" fill="#cedaff">THROUGH {through:%d %b %Y} UTC</text>']
    for i,(value,label) in enumerate(cells):
        x = 155+i*256
        out.append(f'<text x="{x}" y="119" text-anchor="middle" font-size="52" font-weight="700" fill="{colors[i]}">{value}</text>')
        out.append(f'<text x="{x}" y="154" font-size="21" fill="#e6edf3" text-anchor="middle">{label}</text>')
    peak = max(max(counts), 1)
    for i, n in enumerate(counts):
        h = 104*n/peak
        x = 40 + i*36
        if n:
            out.append(f'<rect x="{x}" y="{294-h:.2f}" width="26" height="{h:.2f}" rx="3" fill="{colors[i//7]}"/>')
        else:
            out.append(f'<rect x="{x}" y="292" width="26" height="2" fill="#5b6481"/>')
    for i in range(4):
        first = through - timedelta(days=27-7*i)
        out.append(f'<text x="{40+i*252}" y="328" fill="{colors[i]}" font-size="19">{first:%d %b}</text>')
    out.append('</g></g></svg>')
    return '\n'.join(out) + '\n'


if __name__ == '__main__':
    today = datetime.now(timezone.utc).date()
    through = today - timedelta(days=1)
    counts, repos, followers, weeks = contributions(today) if '--refresh' in sys.argv else (None,None,None,None)
    assets = {'helios': draw(counts, through), 'pulse': telemetry(counts, through, repos, followers, weeks)}
    for name, art in assets.items():
        ElementTree.fromstring(art)
        (ROOT / f'assets/{name}.svg').write_text(art, encoding='utf-8')
