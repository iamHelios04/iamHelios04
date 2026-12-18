"""Draw the Helios banner. Run with --refresh in Actions, or without it for the original art."""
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
      user(login:$login) { contributionsCollection(from:$start,to:$end) {
        contributionCalendar { weeks { contributionDays { date contributionCount } } }
      } }
    }"""
    variables = dict(login=USER, start=f'{today-timedelta(days=29)}T00:00:00Z',
                     end=f'{today}T00:00:00Z')
    req = Request('https://api.github.com/graphql',
                  json.dumps(dict(query=query, variables=variables)).encode(),
                  {'Authorization': 'Bearer ' + os.environ['GH_TOKEN'], 'Content-Type': 'application/json'})
    with urlopen(req, timeout=25) as response:
        data = json.load(response)
    if data.get('errors'):
        raise RuntimeError('Unable to read contribution calendar')
    weeks = data['data']['user']['contributionsCollection']['contributionCalendar']['weeks']
    return calendar(today, weeks)


def draw(counts=None, through=None):
    rng = random.Random(404)
    caption = 'SURAT, INDIA   /   @iamHelios04'
    if counts is not None:
        caption = f'{sum(counts)} CONTRIBUTIONS   /   28 DAYS TO {through:%d %b %Y}'.upper()
    svg = ['''<svg xmlns="http://www.w3.org/2000/svg" width="1280" height="400" viewBox="0 0 1280 400" role="img" aria-labelledby="title desc">
<title id="title">HELIOS · Suraj Chaudhari</title>
<desc id="desc">Malware analysis and reverse engineering. ''' + escape(caption) + '''</desc>
<defs>
<radialGradient id="glow"><stop stop-color="#ff8034"/><stop offset=".32" stop-color="#fe4d0a"/><stop offset=".5" stop-color="#a1290a" stop-opacity=".55"/><stop offset="1" stop-color="#160d14" stop-opacity="0"/></radialGradient>
<radialGradient id="moon" cx=".34" cy=".38" r=".7"><stop stop-color="#090d18"/><stop offset=".81" stop-color="#100e1b"/><stop offset=".96" stop-color="#33141c"/><stop offset="1" stop-color="#9e3115"/></radialGradient>
<radialGradient id="flash"><stop stop-color="#fff"/><stop offset=".13" stop-color="#fff5ba"/><stop offset=".45" stop-color="#ff8423" stop-opacity=".75"/><stop offset="1" stop-color="#ff4300" stop-opacity="0"/></radialGradient>
<linearGradient id="rim" x2=".85" y2=".5"><stop stop-color="#fffdda"/><stop offset=".36" stop-color="#ffb338"/><stop offset="1" stop-color="#fa5214"/></linearGradient>
<style>
@keyframes breathe { 50% {opacity:.52} }
@keyframes orbit { to {transform:rotate(360deg)} }
@media (prefers-reduced-motion:no-preference) {
 .plasma {animation:orbit 90s linear infinite}
 .light {animation:breathe 5s ease-in-out infinite}
}
</style></defs>
<rect width="1280" height="400" rx="18" fill="#070b14"/>
<circle cx="967" cy="200" r="371" fill="url(#glow)"/>''']
    add = svg.append
    for i in range(210):
        x,y = rng.randrange(20,1260),rng.randrange(12,388)
        if 48 < x < 687 and 40 < y < 370:
            continue
        add(f'<circle cx="{x}" cy="{y}" r="{rng.choice([.6,.9,1.5])}" fill="#ffefdb" opacity="{rng.uniform(.16,.8):.2f}"/>')
    add('''<g transform="translate(967 200)" fill="none">
<g transform="rotate(-17)" stroke="#f19866">
<ellipse rx="411" ry="52" opacity=".35"/><ellipse rx="450" ry="66" opacity=".16"/>
<circle cx="-345" cy="28" r="4" fill="#ffa855"/>
</g>
<circle r="236" stroke="#fa9368" opacity=".21"/>
<circle r="184" stroke="#f69b6d" stroke-dasharray="1 7" stroke-width="4" opacity=".48"/>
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
        color = '#ffd899' if val else '#be6a42'
        add(f'<path transform="rotate({i*360/28:.2f})" d="M0 -178v{length:.1f}" stroke="{color}" stroke-width="4" stroke-linecap="round"/>')
    add('''<circle r="113" stroke="#ff7e1c" stroke-width="12"/>
<circle r="112" fill="url(#moon)" stroke="url(#rim)" stroke-width="5"/>
<circle r="110" stroke="#ffde9a" stroke-width="1.5"/>
<g transform="translate(-93 -64)" fill="url(#flash)">
<circle r="55" class="light"/><ellipse rx="116" ry="4"/><ellipse rx="3" ry="48"/>
</g>
</g>
<g font-family="Menlo,Consolas,monospace">
<path d="M66 71h34m-17 -17v34M72 60l22 22M72 82l22 -22" stroke="#ff994e" stroke-width="3"/>
<text x="120" y="80" font-size="24" font-weight="bold" fill="#ffab64" letter-spacing="4">SURAJ CHAUDHARI</text>
<g transform="translate(74 136)" fill="none" stroke="#fff7eb" stroke-width="17">
<path d="M0 0v90M75 0v90M0 44H75M188 8h-78m0 37h67m11 37h-78M226 0v82h70M330 0v90"/>
<circle cx="418" cy="45" r="39" stroke="#ff8840"/>
<path d="M549 8h-56a18 18 0 0 0 0 36h35a19 19 0 0 1 0 38h-58" transform="translate(16 0)"/>
</g>
<text x="67" y="284" fill="#ffe8d9" font-size="24">Malware analysis / Reverse engineering</text>
<path d="M68 326h27" stroke="#ff8134" stroke-width="3"/>
<text x="111" y="333" fill="#b5bacb" font-size="19">''' + caption + '''</text>
</g></svg>''')
    return '\n'.join(svg) + '\n'


if __name__ == '__main__':
    today = datetime.now(timezone.utc).date()
    data = contributions(today) if '--refresh' in sys.argv else None
    art = draw(data, today - timedelta(days=1))
    ElementTree.fromstring(art)
    (ROOT / 'assets/helios.svg').write_text(art, encoding='utf-8')
