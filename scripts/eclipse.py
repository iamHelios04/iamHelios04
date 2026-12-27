"""Draw the Helios banner. Run with --refresh in Actions, or without it for the original art."""
from datetime import datetime, timedelta, timezone
from html import escape
import json
from math import hypot, sin, cos, tau, pi, log2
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
    user = data['data']['user']
    weeks = user['contributionsCollection']['contributionCalendar']['weeks']
    return calendar(today, weeks), int(user['repositories']['totalCount']), int(user['followers']['totalCount'])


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


def telemetry(counts=None, through=None, repos=None, followers=None):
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
    colors = ['#55ffe1', '#60ceff', '#e3a0ff', '#ffbe67']
    cells = [(repos, 'PUBLIC REPO'), (followers, 'FOLLOWER'),
             (sum(counts), 'CONTRIBUTION'), (sum(n > 0 for n in counts), 'ACTIVE DAY')]
    icons = [
        'M18 20V4H6Q3 4 3 7V19Q3 16 6 16H18M3 19Q3 22 6 22H8M13 22H18M8 4V11L10.5 9L13 11V4',
        'M11 4a4 4 0 1 0 0 8a4 4 0 1 0 0-8M3 21Q3 15 11 15T19 21M18 5a4 4 0 0 1 0 7M20 16Q23 17 23 21',
        'M1 12H6M18 12H23M12 6a6 6 0 1 0 0 12a6 6 0 1 0 0-12',
        'M5 5H19Q21 5 21 7V19Q21 21 19 21H5Q3 21 3 19V7Q3 5 5 5M7 3V7M17 3V7M3 10H21M8 15L11 18L16 13',
    ]
    out = ['''<svg xmlns="http://www.w3.org/2000/svg" width="1080" height="414" viewBox="0 0 1080 414" role="img" aria-labelledby="title desc">
<title id="title">GitHub activity over the last 28 complete days</title>
<defs>
 <clipPath id="frame"><rect width="1080" height="414" rx="20"/></clipPath>
 <linearGradient id="sky" x2="0" y2="1">
  <stop stop-color="#070e28"/><stop offset=".36" stop-color="#11153b"/><stop offset=".61" stop-color="#402578"/>
  <stop offset=".79" stop-color="#ea5085"/><stop offset="1" stop-color="#ffb568"/>
 </linearGradient>
 <linearGradient id="spectrum">
  <stop stop-color="#2fffe6"/><stop offset=".32" stop-color="#49baff"/><stop offset=".56" stop-color="#ba87ff"/>
  <stop offset=".78" stop-color="#ff709d"/><stop offset="1" stop-color="#ffca6b"/>
 </linearGradient>
 <radialGradient id="dawn">
  <stop stop-color="#fff697"/><stop offset=".21" stop-color="#ff822d"/><stop offset=".52" stop-color="#f74278" stop-opacity=".79"/><stop offset="1" stop-color="#ee2fa2" stop-opacity="0"/>
 </radialGradient>
 <radialGradient id="blue">
  <stop stop-color="#00e6ff"/><stop offset=".49" stop-color="#007be9" stop-opacity=".7"/><stop offset="1" stop-color="#0533b6" stop-opacity="0"/>
 </radialGradient>
 <linearGradient id="sun" x2="0" y2="1"><stop stop-color="#ffffd2"/><stop offset=".56" stop-color="#ffcf5a"/><stop offset="1" stop-color="#ff6164"/></linearGradient>
 <linearGradient id="ridge" x2="0" y2="1"><stop stop-color="#312170"/><stop offset="1" stop-color="#101236"/></linearGradient>
 <linearGradient id="front" x2="0" y2="1"><stop stop-color="#141844"/><stop offset="1" stop-color="#080e24"/></linearGradient>
 <path id="star" d="M0-7Q.7-1 6 0Q1 .7 0 7Q-.7 1-6 0Q-1-.7 0-7"/>
 <style>
 @media (prefers-reduced-motion:no-preference) {
  .spark {animation:glint 4s ease-in-out infinite alternate}
  .light {animation:glint 8s ease-in-out infinite alternate}
  .meteor {animation:shoot 12s linear infinite}
 }
 @keyframes glint {from{opacity:.44}to{opacity:1}}
 @keyframes shoot {0%,9%,100%{opacity:0}2%,6%{opacity:1}0%{transform:translate(0,0)}9%,100%{transform:translate(-230px,66px)}}
 </style>''']
    add = out.append
    bases = ["#0caaac", "#286bff", "#a232ed", "#ff4c72"]
    for i, color in enumerate(colors):
        add(f'<linearGradient id="week{i}" x2="0" y2="1"><stop stop-color="{color}"/><stop offset="1" stop-color="{bases[i]}"/></linearGradient>')
    add('</defs>')
    add(f'<desc id="desc">{repos} public repositories, {followers} followers. {sum(counts)} contributions over {cells[-1][0]} active days through {through} UTC.</desc>')
    add('''<g clip-path="url(#frame)" font-family="Menlo,Consolas,monospace">
<rect width="1080" height="414" fill="url(#sky)"/>
<ellipse cx="30" cy="282" rx="610" ry="270" fill="url(#blue)" opacity=".85"/>
<ellipse cx="1048" cy="259" rx="410" ry="215" fill="url(#dawn)" opacity=".52"/>
<ellipse cx="455" cy="314" rx="338" ry="149" fill="url(#dawn)"/>
<circle cx="455" cy="306" r="122" fill="url(#dawn)" class="light"/>
<circle cx="455" cy="306" r="58" stroke="#ffce93" stroke-opacity=".5" fill="none"/>
<circle cx="455" cy="306" r="47" fill="url(#sun)"/>
<path d="M409 298H501M409 305H501M410 313H500" stroke="#fc774e" stroke-width="2"/>
<path d="M413 321H497M419 330H491" stroke="#ef577c" stroke-width="4"/>''')
    peak = max(1, max(counts))
    labels = [(54+i*36, 341-136*n/peak) for i,n in enumerate(counts) if n]
    rng = random.Random(28)
    for i in range(100):
        x, y = rng.randrange(1080), rng.randrange(176, 290)
        if hypot((x-455)/1.3, y-306) < 56:
            continue
        if any(abs(x-lx) < 24 and abs(y-ly) < 18 for lx, ly in labels):
            continue
        if i % 10 == 0:
            add(f'<use href="#star" x="{x}" y="{y}" fill="#fff6e9" class="spark" style="animation-delay:-{i*.08:.1f}s"/>')
        else:
            add(f'<circle cx="{x}" cy="{y}" r="{rng.choice((.6,.9,1.2))}" fill="#fff" opacity="{rng.uniform(.35,.9):.2f}"/>')
    add('''<g class="meteor" opacity="0" fill="#fff"><path d="M570 181l95-26-94 28"/><circle cx="571" cy="182" r="2"/></g>
<path d="M0 279L89 240L149 282L252 252L351 291L384 288L429 315L507 310L584 265L655 293L734 247L773 278L878 225L932 264L1033 240L1080 267V414H0Z" fill="#452879" opacity=".65"/>
<path d="M0 276L46 258L78 272L155 227L239 291L286 277L356 312L373 305L455 341L534 309L625 250L651 263L686 246L755 294L844 264L866 266L958 220L1080 287V414H0Z" fill="url(#ridge)"/>
<path d="M0 276L46 258L78 272L155 227L239 291L286 277L356 312L373 305L455 341L534 309L625 250L651 263L686 246L755 294L844 264L866 266L958 220L1080 287" fill="none" stroke="url(#spectrum)" stroke-width="2"/>
<path d="M155 228L239 291L201 274L190 275L173 256L177 269ZM286 278L356 312L312 299Z" fill="#a469d5"/>
<path d="M155 228L73 278L126 257L121 271Z" fill="#2976bd"/>
<path d="M625 251L534 309L588 285L581 295ZM686 247L638 273L665 265L661 275ZM958 221L867 267L915 253L906 270Z" fill="#b65ab7"/>
<path d="M0 278L56 299L118 282L184 314L216 307L278 326L305 319L383 340L464 351L549 328L592 333L685 291L719 308L770 300L845 316L878 301L898 306L984 263L1013 274L1080 248V414H0Z" fill="url(#front)"/>
<path d="M0 309L139 334L173 329L232 342L266 339L356 355H546L669 340L731 324L863 339L948 313L986 319L1080 291V414H0Z" fill="#080e24"/>
<path d="M0 2H1080" stroke="url(#spectrum)" stroke-width="5"/>
<path d="M38 39H49L55 24L64 53L71 34L76 39H88" stroke="#58ffdf" stroke-width="4" fill="none" stroke-linecap="round" stroke-linejoin="round"/>
<text x="104" y="47" fill="#f6f8ff" font-weight="bold" font-size="24">GITHUB ACTIVITY</text>
<text x="350" y="47" fill="#99afe6" font-size="21">/ 28 DAYS</text>
<path d="M38 68H1042" stroke="#5868a4" opacity=".5"/>
<path d="M288 89V154M540 89V154M792 89V154" stroke="#667aba" opacity=".48"/>''')
    add(f'<text x="1042" y="46" text-anchor="end" font-size="20" fill="#dbe2ff">THROUGH {through:%d %b %Y} UTC</text>')
    for i, (value, name) in enumerate(cells):
        x = 162 + 252*i
        size = min(54, 235//len(str(value)))
        offset = len(str(value))*size*.3
        add(f'<path d="{icons[i]}" transform="translate({x-offset-21:.1f} 88) scale(1.35)" stroke="{colors[i]}" fill="none" stroke-width="2" stroke-linejoin="round" stroke-linecap="round"/>')
        add(f'<text x="{x+24}" y="123" font-weight="bold" text-anchor="middle" font-size="{size}" fill="{colors[i]}">{value}</text>')
        label = name if value == 1 else name+'S'
        add(f'<text x="{x}" y="156" text-anchor="middle" font-size="20" letter-spacing="1" fill="#f0f4ff">{label}</text>')
    for i, n in enumerate(counts):
        x, week = 54+i*36, i//7
        day = through - timedelta(days=27-i)
        add(f'<g><title>{day} · {n}</title>')
        if n:
            h = 136*n/peak
            y = 358-h
            add(f'<rect x="{x-14}" y="{y:.2f}" width="28" height="{h:.2f}" rx="4" fill="url(#week{week})" stroke="#070e28" stroke-width="2"/>')
            add(f'<path d="M{x-10} {y+1:.2f}h20" stroke="#fff" stroke-width="2.5" stroke-linecap="round"/>')
            size = min(19, 44//len(str(n)))
            add(f'<text x="{x}" y="{y-10:.2f}" text-anchor="middle" font-size="{size}" fill="#fff" font-weight="bold" stroke="#11142e" stroke-width="4" paint-order="stroke">{n}</text>')
        else:
            add(f'<rect x="{x-12}" y="354" width="24" height="4" rx="2" fill="{colors[week]}" opacity=".54"/>')
        add('</g>')
    for i in range(4):
        first = through - timedelta(days=27-7*i)
        add(f'<text x="{40+i*252}" y="394" fill="{colors[i]}" font-size="20" font-weight="bold">{first:%d %b}</text>')
    add('</g></svg>')
    return '\n'.join(out) + '\n'


if __name__ == '__main__':
    today = datetime.now(timezone.utc).date()
    through = today - timedelta(days=1)
    counts, repos, followers = contributions(today) if '--refresh' in sys.argv else (None,None,None)
    assets = {'helios': draw(counts, through), 'pulse': telemetry(counts, through, repos, followers)}
    for name, art in assets.items():
        ElementTree.fromstring(art)
        (ROOT / f'assets/{name}.svg').write_text(art, encoding='utf-8')
