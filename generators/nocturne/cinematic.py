"""NOCTURNE & CO. — 'Cinematic' redesign (Claude draft v2), from the owner's whisky references.

Mood (references/nocturne/): darkness + one warm key light, smoke / fire / charcoal texture,
an amber glass next to the bottle, product-centred restrained posters, big classic titles with
small letter-spaced caps and a centred info line. Each brand keeps its colours and fonts; only the
colour of the light changes. SNOW RIOT stays white (high-key exception).

    python3 generators/nocturne/cinematic.py   -> rewrites canvases/nocturne/*.dc.html
"""
import os
import random
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from build import (B, SIDE_A, SIDE_B, BLACK, IVORY, BRASS, MUTE_D, PLAY, KSANS, KSERIF, NOTICE, FILES,
                   bottle, page, write, wordmark, uid, f)
from facts import LIQUOR  # noqa: E402
from photo import contact_shadow, cylinder, photo_box, find_photo, ROOT  # noqa: E402
N_PHOTO = {'gin': 'n02_gin', 'fizz': 'n03_fizz', 'feliz': 'n04_feliz', 'snow': 'n05_snow', 'glow': 'n06_glow', 'stac': 'n07_stac'}

GOLD = 'linear-gradient(180deg,#F3DDB0 0%,#C9A46A 45%,#8E6A3A 100%)'

# light colour, glass liquid, floor tint, special texture
LOOK = {
    'gin':   dict(light='#FF1F3D', liquid='#E0203F', glass='rocks', fx='splash', bg='#070607'),
    'fizz':  dict(light='#E0123F', liquid='#C98A3A', glass='highball', fx='bubbles', bg='#08070B'),
    'feliz': dict(light='#FF3E8A', liquid='#F7B8CF', glass='shot', fx='bokeh', bg='#12040A'),
    'snow':  dict(light='#FFFFFF', liquid='#F3F0E8', glass='bowl', fx='frost', bg='#ECE9E3'),
    'glow':  dict(light='#E8743B', liquid='#7A1426', glass='mug', fx='fire', bg='#0B0406'),
    'stac':  dict(light='#C7783A', liquid='#B8692A', glass='rocks', fx='charcoal', bg='#060504'),
}


def gold_text(css):
    return ('background:%s;-webkit-background-clip:text;background-clip:text;color:transparent;%s' % (GOLD, css))


# ---------------------------------------------------------------- atmosphere
def glow(cx, cy, r, color, op=.55):
    return ('<div style="position:absolute;left:%spx;top:%spx;width:%spx;height:%spx;border-radius:50%%;'
            'background:radial-gradient(circle,%s 0%%,rgba(0,0,0,0) 68%%);opacity:%s;pointer-events:none"></div>'
            % (f(cx - r), f(cy - r), f(2 * r), f(2 * r), color, op))


def bokeh(w, h, color, n=16, seed=1, top=0, bottom=None, op=(.08, .32)):
    rnd = random.Random(seed)
    bottom = bottom if bottom is not None else h
    out = []
    for _ in range(n):
        r = rnd.uniform(14, 70)
        x, y = rnd.uniform(-20, w + 20), rnd.uniform(top, bottom)
        out.append('<div style="position:absolute;left:%spx;top:%spx;width:%spx;height:%spx;border-radius:50%%;'
                   'background:%s;opacity:%s;filter:blur(%spx)"></div>'
                   % (f(x - r), f(y - r), f(2 * r), f(2 * r), color, f(rnd.uniform(*op)), f(rnd.uniform(1, 6))))
    return ''.join(out)


def smoke(w, h, color, seed=3, op=.55, blobs=7):
    """Turbulence-displaced soft blobs rising from the bottom of a w×h box."""
    i = uid()
    rnd = random.Random(seed)
    shapes = ''
    for k in range(blobs):
        cx = w * (.2 + .6 * rnd.random())
        cy = h * (.45 + .5 * rnd.random())
        shapes += '<ellipse cx="%s" cy="%s" rx="%s" ry="%s" fill="%s" opacity="%s"/>' % (
            f(cx), f(cy), f(w * rnd.uniform(.12, .3)), f(h * rnd.uniform(.08, .2)), color, f(rnd.uniform(.35, .8)))
    return ('<svg width="%s" height="%s" viewBox="0 0 %s %s" style="display:block;overflow:visible;opacity:%s">'
            '<defs><filter id="%s" x="-30%%" y="-30%%" width="160%%" height="160%%">'
            '<feTurbulence type="fractalNoise" baseFrequency="0.011 0.02" numOctaves="3" seed="%d"/>'
            '<feDisplacementMap in="SourceGraphic" scale="%s"/><feGaussianBlur stdDeviation="%s"/></filter></defs>'
            '<g filter="url(#%s)">%s</g></svg>' % (f(w), f(h), f(w), f(h), op, i, seed, f(w * .22), f(w * .012), i, shapes))


def fire(w, h, seed=5):
    i = uid()
    rnd = random.Random(seed)
    tongues = ''
    for k in range(16):
        x = w * (.15 + .7 * rnd.random())
        hh = h * rnd.uniform(.25, .8) * (1 - abs(x / w - .5) * 1.2)
        ww = w / 10 * rnd.uniform(.6, 1.3)
        tongues += ('<path d="M%s %s C%s %s %s %s %s %s C%s %s %s %s %s %s Z" fill="url(#%sg)"/>' % (
            f(x - ww / 2), f(h), f(x - ww / 2), f(h - hh * .5), f(x - ww * .1), f(h - hh * .7), f(x), f(h - hh),
            f(x + ww * .2), f(h - hh * .6), f(x + ww / 2), f(h - hh * .4), f(x + ww / 2), f(h), i))
    return ('<svg width="%s" height="%s" viewBox="0 0 %s %s" style="display:block;overflow:visible">'
            '<defs><linearGradient id="%sg" x1="0" y1="1" x2="0" y2="0"><stop offset="0" stop-color="#FFB347"/>'
            '<stop offset=".45" stop-color="#E8743B"/><stop offset="1" stop-color="#7A1426" stop-opacity="0"/></linearGradient>'
            '<filter id="%sf"><feTurbulence type="fractalNoise" baseFrequency="0.02 0.06" numOctaves="2" seed="%d"/>'
            '<feDisplacementMap in="SourceGraphic" scale="55"/><feGaussianBlur stdDeviation="9"/></filter></defs>'
            '<g filter="url(#%sf)" opacity=".6" style="mix-blend-mode:screen">%s</g></svg>' % (f(w), f(h), f(w), f(h), i, i, seed, i, tongues))


def charcoal(w, h, seed=7):
    rnd = random.Random(seed)
    out = ['<svg width="%s" height="%s" viewBox="0 0 %s %s" style="display:block;overflow:visible">' % (f(w), f(h), f(w), f(h))]
    x = -30
    while x < w + 30:
        cw = rnd.uniform(60, 130)
        ch = rnd.uniform(40, 90)
        y = h - ch * rnd.uniform(.5, 1)
        pts = [(x, h), (x + cw * .1, y + ch * .3), (x + cw * .35, y), (x + cw * .8, y + ch * .1), (x + cw, y + ch * .5), (x + cw * .95, h)]
        d = 'M' + ' L'.join('%s %s' % (f(a), f(b)) for a, b in pts) + ' Z'
        out.append('<path d="%s" fill="#141110" stroke="#2a221c" stroke-width="1"/>' % d)
        out.append('<path d="M%s %s L%s %s" stroke="#C7783A" stroke-opacity="%s" stroke-width="1.5"/>' % (
            f(x + cw * .35), f(y), f(x + cw * .8), f(y + ch * .1), f(rnd.uniform(.25, .6))))
        x += cw * .8
    out.append('</svg>')
    return ''.join(out)


def droplets(w, h, color, seed=9, n=14):
    rnd = random.Random(seed)
    out = ['<svg width="%s" height="%s" viewBox="0 0 %s %s" style="display:block;overflow:visible">' % (f(w), f(h), f(w), f(h))]
    for _ in range(n):
        r = rnd.uniform(3, 11)
        x, y = rnd.uniform(0, w), rnd.uniform(0, h)
        out.append('<ellipse cx="%s" cy="%s" rx="%s" ry="%s" fill="%s" opacity="%s"/><circle cx="%s" cy="%s" r="%s" fill="#fff" opacity=".6"/>' % (
            f(x), f(y), f(r), f(r * 1.25), color, f(rnd.uniform(.6, .95)), f(x - r * .3), f(y - r * .4), f(r * .3)))
    out.append('</svg>')
    return ''.join(out)


# ---------------------------------------------------------------- glassware
def glass(kind, liquid, h, light='#fff', ice=False):
    i = uid()
    if kind == 'highball':
        w, vb = h * .5, (100, 200)
        body = ('<path d="M10 4 H90 L84 196 H16 Z" fill="rgba(255,255,255,.06)" stroke="rgba(255,255,255,.5)" stroke-width="1.5"/>'
                '<path d="M12.5 50 H87.5 L84.3 194 H15.7 Z" fill="url(#{i}l)"/>'
                + ''.join('<circle cx="%d" cy="%d" r="%s" fill="#fff" opacity=".5"/>' % (20 + (k * 37) % 60, 60 + (k * 53) % 130, 1 + k % 3)
                          for k in range(14)))
        lq = (liquid, liquid)
    elif kind == 'shot':
        w, vb = h * .75, (120, 160)
        body = ('<path d="M8 6 H112 L98 154 H22 Z" fill="rgba(255,255,255,.1)" stroke="rgba(255,255,255,.6)" stroke-width="2"/>'
                '<path d="M14 40 H106 L96 150 H24 Z" fill="url(#{i}l)"/>')
        lq = (liquid, liquid)
    elif kind == 'bowl':
        w, vb = h * 1.8, (180, 100)
        body = ('<path d="M4 8 H176 C172 70 140 96 90 96 C40 96 8 70 4 8 Z" fill="#fff" stroke="#d8d3c8" stroke-width="1.5"/>'
                '<ellipse cx="90" cy="12" rx="80" ry="8" fill="url(#{i}l)"/>')
        lq = (liquid, '#e3ddd0')
    elif kind == 'mug':
        w, vb = h * .9, (140, 160)
        body = ('<path d="M104 50 C138 50 138 110 104 112" fill="none" stroke="rgba(255,255,255,.5)" stroke-width="6"/>'
                '<path d="M10 6 H110 V140 Q110 156 94 156 H26 Q10 156 10 140 Z" fill="rgba(255,255,255,.08)" stroke="rgba(255,255,255,.55)" stroke-width="2"/>'
                '<path d="M13 30 H107 V139 Q107 153 93 153 H27 Q13 153 13 139 Z" fill="url(#{i}l)"/>'
                '<circle cx="52" cy="40" r="11" fill="#E8743B"/><circle cx="52" cy="40" r="7" fill="#F6C27A"/>'
                '<rect x="70" y="20" width="6" height="40" rx="3" fill="#6b3a1e" transform="rotate(20 73 40)"/>')
        lq = (liquid, '#3a0712')
    else:  # rocks
        w, vb = h * 1.05, (170, 160)
        ribs = ''.join('<line x1="%d" y1="70" x2="%d" y2="150" stroke="#fff" stroke-opacity=".12" stroke-width="3"/>' % (24 + k * 15, 26 + k * 14.6)
                       for k in range(9))
        cubes = ('<rect x="36" y="58" width="46" height="44" rx="6" fill="rgba(255,255,255,.35)" stroke="rgba(255,255,255,.7)" transform="rotate(-12 59 80)"/>'
                 '<rect x="84" y="54" width="42" height="40" rx="6" fill="rgba(255,255,255,.28)" stroke="rgba(255,255,255,.6)" transform="rotate(14 105 74)"/>') if ice else ''
        body = ('<path d="M8 8 H162 L154 150 Q153 158 144 158 H26 Q17 158 16 150 Z" fill="rgba(255,255,255,.07)" stroke="rgba(255,255,255,.55)" stroke-width="2"/>'
                '<path d="M11 70 H159 L153.5 148 Q152.5 155 144 155 H26 Q17.5 155 16.5 148 Z" fill="url(#{i}l)"/>'
                + cubes + ribs +
                '<path d="M16 150 Q85 170 154 150" stroke="#fff" stroke-opacity=".35" stroke-width="3" fill="none"/>')
        lq = (liquid, liquid)
    defs = ('<defs><linearGradient id="{i}l" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="%s" stop-opacity=".95"/>'
            '<stop offset="1" stop-color="%s"/></linearGradient></defs>' % (light if kind != 'bowl' else lq[0], lq[1]))
    hl = '<rect x="%s" y="10" width="5" height="%s" fill="#fff" opacity=".35"/>' % (f(vb[0] * .14), f(vb[1] * .8)) if kind not in ('bowl',) else ''
    GSIL = {'rocks': ('M8 8 H162 L154 150 Q153 158 144 158 H26 Q17 158 16 150 Z', (8, 162, 8, 158)),
            'highball': ('M10 4 H90 L84 196 H16 Z', (10, 90, 4, 196)),
            'shot': ('M8 6 H112 L98 154 H22 Z', (8, 112, 6, 154)),
            'mug': ('M10 6 H110 V140 Q110 156 94 156 H26 Q10 156 10 140 Z', (10, 110, 6, 156))}
    over = cylinder(GSIL[kind][0], *GSIL[kind][1], 'glass', light, .8) if kind in GSIL else ''
    svg = (defs + '<g style="mix-blend-mode:normal">' + body + '</g>' + hl + over).replace('{i}', i)
    svg = svg.replace('stop-color="%s" stop-opacity=".95"' % light, 'stop-color="%s" stop-opacity=".95"' % lq[0])
    return ('<svg width="%s" height="%s" viewBox="0 0 %d %d" style="display:block;overflow:visible">%s</svg>'
            % (f(w), f(h), vb[0], vb[1], svg))


# ---------------------------------------------------------------- product stage
BOTTLE_H = {'gin': 470, 'can': 380, 'makgeolli': 470, 'tequila': 380, 'whisky': 500}
GLASS_H = {'rocks': 150, 'highball': 250, 'shot': 120, 'bowl': 92, 'mug': 160}


def stage(b, width, height, scale=1.0, seed=1, floor_y=None, role='scene'):
    """Product + glass + atmosphere in a width×height box (absolute children)."""
    ph = photo_stage(b, width, height, role=role)
    if ph:
        return ph
    L = LOOK[b['key']]
    light = L['light'] if b['key'] != 'snow' else '#FFFFFF'
    fy = floor_y if floor_y is not None else height * .86
    bh = BOTTLE_H[b['kind']] * scale
    gh = GLASS_H[L['glass']] * scale
    cx = width / 2
    out = []
    # back light
    if b['key'] == 'snow':
        out.append(glow(cx, fy - bh * .55, bh * .95, '#FFFFFF', .95))
    else:
        out.append(glow(cx, fy - bh * .55, bh * .9, light, .5))
        out.append(glow(cx, fy - bh * .5, bh * .45, '#FFE2B8', .16))
    # texture behind
    if L['fx'] == 'fire':
        out.append('<div style="position:absolute;left:%spx;top:%spx">%s</div>' % (f(cx - width * .45), f(fy - bh * .9), fire(width * .9, bh * .9, seed)))
    if L['fx'] in ('bokeh', 'bubbles', 'splash'):
        out.append(bokeh(width, fy, light, 14, seed, top=height * .02, bottom=fy - 40, op=(.08, .3)))
    # floor
    floor = 'rgba(255,255,255,.05)' if b['key'] != 'snow' else 'rgba(0,0,0,.05)'
    out.append('<div style="position:absolute;left:0;right:0;top:%spx;height:%spx;background:linear-gradient(180deg,%s,rgba(0,0,0,0))"></div>'
               % (f(fy), f(height - fy), floor))
    out.append('<div style="position:absolute;left:%spx;width:%spx;top:%spx;height:2px;background:radial-gradient(%s,rgba(0,0,0,0) 70%%);opacity:.6"></div>'
               % (f(cx - width * .4), f(width * .8), f(fy), light))
    # bottle (+ reflection)
    bsvg = bottle(b, bh)
    bw = float(bsvg.split('width="')[1].split('"')[0])
    bx = cx - bw * .78
    shadow = 'rgba(0,0,0,.6)' if b['key'] != 'snow' else 'rgba(60,50,40,.18)'
    out.append(contact_shadow(bx + bw / 2, fy, bw * 1.5, b['key'] != 'snow', .85 if b['key'] != 'snow' else .3))
    out.append('<div style="position:absolute;left:%spx;top:%spx;filter:drop-shadow(0 0 30px %s) drop-shadow(0 24px 30px %s)">%s</div>'
               % (f(bx), f(fy - bh), light + '55' if b['key'] != 'snow' else 'rgba(255,255,255,0)', shadow, bsvg))
    out.append('<div style="position:absolute;left:%spx;top:%spx;transform:scaleY(-1);transform-origin:top;opacity:.14;'
               '-webkit-mask-image:linear-gradient(0deg,#000,transparent 35%%);mask-image:linear-gradient(0deg,#000,transparent 35%%)">%s</div>'
               % (f(bx), f(fy + bh), bsvg))
    # glass
    gsvg = glass(L['glass'], L['liquid'], gh, light if b['key'] != 'snow' else '#FFFFFF', ice=b['key'] in ('stac', 'gin'))
    gw = float(gsvg.split('width="')[1].split('"')[0])
    gx = bx + bw * .9
    out.append('<div style="position:absolute;left:%spx;top:%spx;filter:drop-shadow(0 16px 20px %s)">%s</div>'
               % (f(gx), f(fy - gh), shadow, gsvg))
    # texture in front
    if L['fx'] == 'charcoal':
        out.append('<div style="position:absolute;left:%spx;top:%spx">%s</div>' % (f(cx - width * .5), f(fy - 36), charcoal(width, 90 * scale + 10, seed)))
    if L['fx'] in ('charcoal', 'frost'):
        col = '#C7783A' if L['fx'] == 'charcoal' else '#FFFFFF'
        out.append('<div style="position:absolute;left:%spx;top:%spx">%s</div>' % (f(cx - width * .45), f(fy - bh * .55), smoke(width * .9, bh * .7, col, seed, .7 if L['fx'] == 'charcoal' else .9)))
    if L['fx'] == 'splash':
        out.append('<div style="position:absolute;left:%spx;top:%spx">%s</div>' % (f(gx - 30), f(fy - gh - 120), droplets(gw + 60, 110, light, seed)))
    return ''.join(out)


# ---------------------------------------------------------------- banners
SEEDS = {'gin': 3, 'fizz': 8, 'feliz': 14, 'snow': 21, 'glow': 27, 'stac': 33}
TITLE_SIZE = {'gin': 150, 'fizz': 170, 'feliz': 140, 'snow': 96, 'glow': 120, 'stac': 112}
COPY_FONT = {'gin': "font-family:'Anton',sans-serif;text-transform:uppercase", 'fizz': "font-family:'Bebas Neue',sans-serif",
             'feliz': "font-family:'Abril Fatface',serif", 'snow': KSERIF + ';font-weight:300',
             'glow': "font-family:'Archivo Black',sans-serif", 'stac': "font-family:'Cormorant Garamond',serif;font-style:italic"}



# ---------------------------------------------------------------- photo labels
# GPT's product photos have blank labels; the brand name is set here, in photo pixel space (1254 px wide),
# as (centre x, centre y, width, html). Placed only when that photo is in assets/.
LABELS = {
    'gin': (878, 700, 200, '<div style="font-family:Anton,sans-serif;line-height:.95;color:#FFE9EC;opacity:.86;text-shadow:0 0 6px rgba(255,40,70,.5)">'
                           '<div style="font-size:52px;color:#FF5A70">RED</div><div style="font-size:40px">NOEL GIN</div>'
                           '<div style="font-family:\'Noto Sans KR\',sans-serif;font-size:9px;letter-spacing:.3em;margin-top:8px">NOCTURNE &amp; CO.</div></div>'),
    'fizz': (966, 600, 190, '<div style="font-family:\'Bebas Neue\',sans-serif;font-size:58px;letter-spacing:.06em;color:#E3C27A;opacity:.92;'
                            'transform:rotate(-90deg);white-space:nowrap">MIDNIGHT <span style="color:#E0123F">FIZZ</span></div>'),
    'feliz': (899, 735, 300, '<div style="font-family:\'Abril Fatface\',serif;font-size:46px;line-height:1;color:#FFE3EE;opacity:.9;'
                             'text-shadow:0 1px 8px rgba(120,0,40,.45)">Feliz<br>Noche</div>'),
    'snow': (915, 600, 120, '<div style="display:flex;flex-direction:column;align-items:center;gap:150px">'
                            '<div style="writing-mode:vertical-rl;font-family:\'Noto Serif KR\',serif;font-weight:300;font-size:24px;letter-spacing:.34em;color:#3A3835;opacity:.78">SNOW RIOT</div>'
                            '</div>'),
    'snow2': (915, 769, 44, '<div style="font-family:\'Noto Serif KR\',serif;font-size:30px;line-height:1;color:#FBF8F2;opacity:.95">雪</div>'),
    'glow': (982, 640, 300, '<div style="font-family:\'Archivo Black\',sans-serif;font-size:44px;line-height:1;color:#F6DCC8;opacity:.9">GLOW<br>'
                            '<span style="color:#F08A4B">WINE</span></div>'),
    'stac': (886, 665, 226, '<div style="font-family:Cinzel,serif;color:#1C140E;opacity:.88;display:flex;flex-direction:column;align-items:center;gap:12px">'
                            '<div style="font-size:30px;letter-spacing:.08em">STACVORE</div><div style="width:70px;height:1px;background:#8C4A1C"></div>'
                            '<div style="font-family:\'Cormorant Garamond\',serif;font-style:italic;font-size:19px;color:#3B2617">Single Malt Scotch Whisky</div>'
                            '<div style="font-family:\'Noto Sans KR\',sans-serif;font-size:9px;letter-spacing:.3em;margin-top:26px;color:#3B2617">NOCTURNE &amp; CO.</div></div>'),
}


def photo_size(path_url):
    try:
        from PIL import Image
        return Image.open(os.path.join(ROOT, path_url.replace('../../', ''))).size
    except Exception:
        return (1254, 1254)


PRINTED = {'gin', 'glow', 'feliz', 'stac'}

# v2 photo roles: a product appears as a scene on its banner, as a clean pack shot in cards and
# landing tiles, and (STACVORE) as a tube shot on the detail hero, so one photo is not repeated
# across the set. Each role falls back to the scene photo until GPT delivers the file.
ROLE_PHOTO = {'pack': 'n_pack_%s', 'hero': {'stac': 'n13_stac_tube'}}


def photo_name(key, role='scene'):
    alt = ROLE_PHOTO.get(role)
    name = alt.get(key) if isinstance(alt, dict) else (alt % key if alt else None)
    if name and find_photo('nocturne', name):
        return name
    return N_PHOTO[key]


def printed(key):
    # a product whose v2 pack shot exists has its label printed in the photo: no code label on top
    return key in PRINTED or bool(find_photo('nocturne', 'n_pack_%s' % key))


def full_copy(b):
    # the Korean line translates the whole confirmed copy, so show the whole English line too
    return b['copy'] + (' ' + b['copy2'] if b.get('copy2') else '')


def label_overlay(key, scale, dx=0, dy=0):
    if printed(key):
        return ''
    out = []
    for k in (key, key + '2'):
        if k not in LABELS:
            continue
        cx, cy, w, html = LABELS[k]
        out.append('<div style="position:absolute;left:%spx;top:%spx;width:%spx;height:0;display:flex;align-items:center;justify-content:center;'
                   'text-align:center;transform:scale(%s);transform-origin:center">%s</div>'
                   % (f(cx * scale + dx - w / 2), f(cy * scale + dy), f(w), f(scale * 1.0), html))
    return ''.join(out)


def banner_photo(b, bg, light):
    """Full-bleed product photo with labels and soft fades for the title and copy."""
    url = find_photo('nocturne', N_PHOTO[b['key']])
    if not url:
        return None
    w, h = photo_size(url)
    if printed(b['key']):
        # Keep the printed package clear of the title and bottom copy.
        return (f'<div style="position:absolute;inset:0;background:{bg}"></div>'
                f'<div style="position:absolute;left:365px;top:294px;width:650px;height:650px;'
                f'background:url({url}) center/cover;mask-image:linear-gradient(90deg,transparent,black 18%,black 86%,transparent),'
                'linear-gradient(transparent,black 3%,black 89%,transparent);mask-composite:intersect"></div>')
    sc = 1080.0 / w
    top = 'rgba(255,255,255,.85)' if light else bg
    dy = 200 if b['key'] in ('gin', 'stac') else 120  # keep the bottle cap clear of the track line
    mk = 'linear-gradient(180deg,rgba(0,0,0,0) %spx,#000 %spx)' % (dy, dy + 220)
    return ('<div style="position:absolute;inset:0;background:%s"></div>'
            '<div style="position:absolute;inset:0;background:url(%s) 50%% %spx/1080px auto no-repeat;-webkit-mask-image:%s;mask-image:%s"></div>'
            '<div style="position:absolute;inset:0">%s</div>'
            '<div style="position:absolute;left:0;right:0;top:0;height:330px;background:linear-gradient(180deg,%s 0%%,rgba(0,0,0,0) 100%%)"></div>'
            '<div style="position:absolute;left:0;right:0;bottom:0;height:300px;background:linear-gradient(0deg,%s 0%%,%s 45%%,rgba(0,0,0,0) 100%%)"></div>'
            % ('#F1EFEA' if light else bg, url, dy, mk, mk, label_overlay(b['key'], sc, 0, dy), top, top, top.replace('.85', '.6') if light else bg + 'B3'))


FOCUS = {'gin': .66, 'fizz': .66, 'feliz': .7, 'snow': .73, 'glow': .66, 'stac': .72}  # product x in the photo


def pack_bg(url):
    """Backdrop colour of a pack shot, sampled from its top-left corner."""
    try:
        from PIL import Image
        im = Image.open(os.path.join(ROOT, 'canvases', 'nocturne', url)).convert('RGB')
        return '#%02X%02X%02X' % im.getpixel((8, 8))
    except Exception:
        return '#D8D8DA'


def photo_stage(b, width, height, focus=True, role='scene'):
    """Product photo filling a width×height box (cover), labelled, edges feathered.
    Narrow boxes slide toward the product (FOCUS) so it stays in frame."""
    name = photo_name(b['key'], role)
    url = find_photo('nocturne', name)
    if not url:
        return None
    if name.startswith('n_pack_'):
        # studio pack shot (grey seamless): show the whole bottle on its own backdrop, never cropped or vignetted
        return ('<div style="position:absolute;left:0;top:0;width:%spx;height:%spx;overflow:hidden;background:%s url(%s) center/contain no-repeat"></div>'
                % (f(width), f(height), pack_bg(url), url))
    pw, phh = photo_size(url)
    sc = max(width / float(pw), height / float(phh))
    fx = FOCUS[b['key']] if focus and not printed(b['key']) else .5
    px = min(1, max(0, (fx * pw * sc - width / 2) / (pw * sc - width))) if pw * sc > width + 1 else .5
    ph = photo_box('nocturne', photo_name(b['key'], role), f(width), f(height), pos='%s%% 50%%' % f(px * 100),
                   fade=LOOK[b['key']]['bg'] if b['key'] != 'snow' else None)
    dx, dy = (width - pw * sc) * px, (height - phh * sc) / 2
    return ('<div style="position:absolute;left:0;top:0;width:%spx;height:%spx;overflow:hidden">%s%s</div>'
            % (f(width), f(height), ph, label_overlay(b['key'], sc, dx, dy)))


def notice_line(color, bottom=18):
    """Fictional-brand note + alcohol warning, required on every liquor artboard."""
    return ('<p style="position:absolute;left:40px;right:40px;bottom:%dpx;margin:0;text-align:center;font-size:11px;'
            'line-height:1.4;letter-spacing:0;color:%s;opacity:.75">%s</p>' % (bottom, color, NOTICE))


def banner(b):
    L = LOOK[b['key']]
    light = b['key'] == 'snow'
    fg = '#1A1A1A' if light else ('#FFE3EE' if b['key'] == 'feliz' else b['fg'])
    sub = '#77736B' if light else ('#D99AB6' if b['key'] == 'feliz' else b['sub'])
    name = b['name'] if b['upper'] else b['name'].title()
    title_style = b['font'] + ';font-weight:400;font-size:%dpx;line-height:1;white-space:nowrap' % TITLE_SIZE[b['key']]
    if b['key'] == 'stac':
        title_style = gold_text(title_style)
    else:
        title_style += ';color:%s' % (b['accent'] if b['key'] not in ('fizz', 'glow', 'snow') else fg)
    title_html = name if b['key'] != 'fizz' else 'MID<span style="color:#E0123F">N</span>IGHT FIZZ'
    if b['key'] == 'glow':
        title_style += ";font-family:Georgia,serif;font-weight:900;letter-spacing:-5px;font-size:135px"
        title_html = 'Glow <span style="color:#E8743B">Wine</span>'
    copy = b['copy'] + (' ' + b['copy2'] if b.get('copy2') else '')
    cs = {'gin': 34, 'fizz': 40, 'feliz': 30, 'snow': 30, 'glow': 28, 'stac': 34}[b['key']]
    root = (
        '<div style="width:1080px;height:1080px;box-sizing:border-box;position:relative;overflow:hidden;'
        'background:radial-gradient(120%% 90%% at 50%% 55%%,%(bg2)s 0%%,%(bg)s 70%%);color:%(fg)s;%(ks)s">'
        '%(stage)s'
        '<div style="position:absolute;left:0;right:0;top:64px;display:flex;flex-direction:column;align-items:center;gap:22px;text-align:center">'
        '<span style="font-size:14px;letter-spacing:.34em;color:%(sub)s">%(type)s<span style="letter-spacing:.04em"> · %(type_ko)s</span></span>'
        '<h1 style="margin:0;%(ts)s">%(title)s</h1>'
        '<span style="font-size:13px;letter-spacing:.3em;color:%(sub)s">NOCTURNE &amp; CO. · %(side)s · TRACK %(track)s'
        '<span style="letter-spacing:.04em"> · %(side_ko)s %(no)s번</span></span></div>'
        '<div style="position:absolute;left:60px;right:60px;bottom:60px;display:flex;flex-direction:column;align-items:center;gap:14px;text-align:center">'
        '<p style="margin:0;%(cf)s;font-size:%(cs)spx;line-height:1.15;color:%(fg)s">%(copy)s</p>'
        '<p style="margin:0;font-size:18px;color:%(sub)s">%(ko)s</p>'
        '<div style="width:100%%;height:1px;background:%(sub)s;opacity:.35;margin-top:8px"></div>'
        '<div style="width:100%%;display:flex;justify-content:space-between;font-size:13px;letter-spacing:.2em;color:%(sub)s">'
        '<span>%(notes)s</span><span style="letter-spacing:.04em">%(notes_ko)s</span><span>%(abv)s ABV</span></div></div>'
        '%(notice)s</div>') % dict(notice=notice_line(sub),
        bg=L['bg'], bg2=('#FFFFFF' if light else _mix(L['light'], L['bg'])), fg=fg, sub=sub, ks=KSANS,
        stage=banner_photo(b, L['bg'], light) or ('<div style="position:absolute;left:0;top:250px;width:1080px;height:660px">%s</div>' % stage(b, 1080, 660, 1.0, seed=SEEDS[b['key']])),
        type=b['type'], type_ko=b['type_ko'], ts=title_style, title=title_html, side='SIDE ' + b['track'][0],
        track=b['track'], side_ko=b['track'][0] + '면', no=b['track'][1], cf=COPY_FONT[b['key']], cs=cs, copy=copy,
        ko=b['ko'], notes=' · '.join(b['notes']), notes_ko=b['notes_ko'], abv=b['abv'])
    return root


def _mix(c1, c2, t=.22):
    a = [int(c1[i:i + 2], 16) for i in (1, 3, 5)]
    b = [int(c2[i:i + 2], 16) for i in (1, 3, 5)]
    return '#%02X%02X%02X' % tuple(int(b[k] + (a[k] - b[k]) * t) for k in range(3))


# ---------------------------------------------------------------- main banner (line-up)
LINEUP_LABELS = [  # (cx, cy, width, rotate, html) in n01_lineup.jpg pixels (1672x941); containers are blank, names are code text
    (277, 610, 360, -90, '<div style="font-family:\'Bebas Neue\',sans-serif;font-size:50px;letter-spacing:.06em;color:#E3C27A;white-space:nowrap">MIDNIGHT <span style="color:#E0123F">FIZZ</span></div>'),
    (434, 390, 160, 0, '<div style="font-family:\'Archivo Black\',sans-serif;font-size:34px;line-height:1;color:#F6DCC8">GLOW<br><span style="color:#F08A4B">WINE</span></div>'),
    (677, 470, 190, 0, '<div style="font-family:Anton,sans-serif;line-height:.95;color:#FFE9EC;opacity:.9"><div style="font-size:50px;color:#FF5A70">RED</div><div style="font-size:36px">NOEL GIN</div></div>'),
    (922, 400, 180, 0, '<div style="font-family:\'Noto Serif KR\',serif;font-weight:300;color:#2A2622;display:flex;flex-direction:column;align-items:center;gap:10px"><div style="font-size:44px;line-height:1;color:#C8102E">雪</div><div style="font-size:17px;letter-spacing:.3em">SNOW RIOT</div></div>'),
    (1085, 690, 300, 0, '<div style="font-family:\'Abril Fatface\',serif;font-size:50px;line-height:1;color:#FFE3EE;text-shadow:0 1px 8px rgba(120,0,40,.45)">Feliz Noche</div>'),
    (1350, 440, 220, 0, '<div style="font-family:Cinzel,serif;color:#F6E6C8;text-shadow:0 1px 6px rgba(40,15,0,.7);display:flex;flex-direction:column;align-items:center;gap:8px"><div style="font-size:30px;letter-spacing:.08em">STACVORE</div><div style="width:60px;height:1px;background:#E7B070"></div></div>'),
]


def lineup_labels(W, H, pw=1672, ph=941):
    sc = max(W / pw, H / ph)
    ox, oy = (W - pw * sc) / 2, (H - ph * sc) / 2
    return ''.join('<div style="position:absolute;left:%spx;top:%spx;width:%spx;height:0;display:flex;align-items:center;justify-content:center;'
                   'text-align:center;transform:scale(%s) rotate(%sdeg);transform-origin:center">%s</div>'
                   % (f(ox + cx * sc - w / 2), f(oy + cy * sc), f(w), f(sc), rot, html) for cx, cy, w, rot, html in LINEUP_LABELS)


def lineup(width, fy, scale, seed=11, light_bg=False, brands=None, photo='n01_lineup'):
    """Six bottles side by side on one surface, each in its own light."""
    if photo != 'n01_lineup' and not find_photo('nocturne', photo):
        photo = 'n01_lineup'  # until the v2 group shot for this board exists
    ph = photo_box('nocturne', photo, f(width), f(fy + 60)) if brands is None else None
    if ph:  # soft rectangular edges (an oval feather erased the outer bottles)
        mk = 'linear-gradient(90deg,transparent,#000 6%,#000 94%,transparent),linear-gradient(180deg,transparent,#000 14%,#000 86%,transparent)'
        ph = ph.replace('no-repeat"', 'no-repeat;-webkit-mask-image:%s;mask-image:%s;-webkit-mask-composite:source-in;mask-composite:intersect"' % (mk, mk))
    if ph:
        return ph
    out = [bokeh(width, fy, '#C9A46A', 18, seed, top=0, bottom=fy - 60, op=(.05, .18))]
    brands = brands or (SIDE_A + SIDE_B)
    slot = width / len(brands)
    for k, b in enumerate(brands):
        L = LOOK[b['key']]
        bh = BOTTLE_H[b['kind']] * scale
        svg = bottle(b, bh)
        bw = float(svg.split('width="')[1].split('"')[0])
        cx = slot * (k + .5)
        col = L['light'] if b['key'] != 'snow' else '#FFFFFF'
        out.append(glow(cx, fy - bh * .5, bh * .7, col, .45))
        out.append('<div style="position:absolute;left:%spx;top:%spx;filter:drop-shadow(0 0 18px %s) drop-shadow(0 18px 20px rgba(0,0,0,.7))">%s</div>'
                   % (f(cx - bw / 2), f(fy - bh), col + '66', svg))
        out.append('<div style="position:absolute;left:%spx;top:%spx;transform:scaleY(-1);transform-origin:top;opacity:.12;'
                   '-webkit-mask-image:linear-gradient(0deg,#000,transparent 40%%);mask-image:linear-gradient(0deg,#000,transparent 40%%)">%s</div>'
                   % (f(cx - bw / 2), f(fy + bh), svg))
    out.append('<div style="position:absolute;left:0;right:0;top:%spx;height:1px;background:linear-gradient(90deg,transparent,#C9A46A,transparent);opacity:.5"></div>' % f(fy))
    out.append('<div style="position:absolute;left:%spx;top:%spx">%s</div>' % (f(width * .05), f(fy - 160), smoke(width * .9, 200, '#C9A46A', seed, .35, 9)))
    return ''.join(out)


def build_main():
    root = (
        '<div style="width:1080px;height:1080px;box-sizing:border-box;position:relative;overflow:hidden;'
        'background:radial-gradient(110%% 80%% at 50%% 70%%,#1C1610 0%%,#070606 70%%);color:%(iv)s;%(ks)s">'
        '<div style="position:absolute;left:30px;top:470px;width:1020px;height:520px">%(lineup)s</div>'
        '<div style="position:absolute;left:0;right:0;top:72px;display:flex;flex-direction:column;align-items:center;gap:20px;text-align:center">'
        '<span style="font-size:14px;letter-spacing:.36em;color:%(md)s">SIX MOODS · ONE HOUSE<span style="letter-spacing:.04em"> · 여섯 기분, 하나의 집</span></span>'
        '<h1 style="margin:0;%(gt)s">NOCTURNE <span style="font-style:italic">&amp;</span> CO.</h1>'
        '<p style="margin:0;%(pl)s;font-style:italic;font-size:44px;color:%(iv)s;line-height:1.1">Pour the mood. Play the moment.</p>'
        '<p style="margin:0;font-size:18px;color:%(md)s">기분을 따르고, 순간을 연주해.</p></div>'
        '<div style="position:absolute;left:60px;right:60px;bottom:52px;display:flex;justify-content:space-between;font-size:13px;letter-spacing:.2em;color:%(md)s">'
        '<span style="%(pl)s;font-style:italic;letter-spacing:0;font-size:17px">Every mood has its own song.</span>'
        '<span style="letter-spacing:.04em">모든 기분에는 저마다의 노래가 있어.</span><span>EST. 2026</span></div>'
        '%(notice)s</div>') % dict(notice=notice_line(MUTE_D, 16), iv=IVORY, md=MUTE_D, ks=KSANS, pl=PLAY, lineup=lineup(1020, 440, .62, photo='n11_main_square'),
                         gt=gold_text(PLAY + ';font-weight:400;font-size:104px;line-height:1;letter-spacing:.01em;white-space:nowrap'))
    write('Main.dc.html', page('NOCTURNE &amp; CO. 메인 배너', 1080, 1080, root))


# ---------------------------------------------------------------- cards
def card_frame(n, inner, bg='radial-gradient(110% 80% at 50% 45%,#1A140F 0%,#070606 72%)'):
    return ('<div style="width:1080px;height:1350px;box-sizing:border-box;position:relative;overflow:hidden;background:%s;color:%s;%s">'
            '%s'
            '<div style="position:absolute;left:80px;right:80px;top:60px;display:flex;justify-content:space-between;font-size:13px;letter-spacing:.3em;color:%s">'
            '<span>NOCTURNE &amp; CO.</span><span>POUR THE MOOD<span style="letter-spacing:.04em"> · 기분을 따라</span></span><span>%02d / 04</span></div>'
            '%s</div>' % (bg, IVORY, KSANS, inner, MUTE_D, n, notice_line(MUTE_D, 22)))


def build_cards():
    s = B['stac']
    hero_ph = photo_box('nocturne', 'n09_stac_glass', 1080, 1350, '50% 70%')
    hero = (hero_ph + '<div style="position:absolute;left:0;right:0;top:0;height:520px;background:linear-gradient(180deg,rgba(7,6,6,.85),rgba(7,6,6,0))"></div>'
            '<div style="position:absolute;left:0;right:0;bottom:0;height:520px;background:linear-gradient(0deg,rgba(7,6,6,.92),rgba(7,6,6,0))"></div>') if hero_ph else ('<div style="position:absolute;left:0;top:0;width:1080px;height:1350px">'
            + bokeh(1080, 900, '#E7B070', 22, 21, top=40, bottom=880, op=(.06, .28)) + '</div>'
            + glow(540, 760, 420, '#C7783A', .45)
            + '<div style="position:absolute;left:340px;top:560px;filter:drop-shadow(0 30px 40px rgba(0,0,0,.7))">%s</div>' % glass('rocks', '#B8692A', 380, '#E7B070', True)
            + '<div style="position:absolute;left:200px;top:520px">%s</div>' % smoke(680, 420, '#C7783A', 4, .55))
    c1 = card_frame(1, hero + (
        '<div style="position:absolute;left:0;right:0;top:150px;display:flex;flex-direction:column;align-items:center;gap:18px;text-align:center">'
        '<span style="font-size:15px;letter-spacing:.4em;color:%s">SIX MOODS · SIX SONGS<span style="letter-spacing:.04em"> · 여섯 기분, 여섯 곡</span></span>'
        '<h1 style="margin:0;%s">Pour the mood.</h1>'
        '<p style="margin:0;font-size:22px;color:%s">기분을 따라.</p></div>'
        '<div style="position:absolute;left:80px;right:80px;bottom:150px;text-align:center;display:flex;flex-direction:column;gap:14px">'
        '<p style="margin:0;%s;font-size:46px;line-height:1.3">6가지 기분, 6곡의 노래</p>'
        '<p style="margin:0;font-size:20px;color:%s">오늘 기분엔 어떤 한 잔이 어울릴까?</p></div>'
        '<div style="position:absolute;left:80px;right:80px;bottom:60px;display:flex;justify-content:space-between;font-size:16px;color:%s">'
        '<span>NOCTURNE &amp; CO.</span><span>옆으로 넘겨서 확인하기 →</span></div>'
    ) % (BRASS, gold_text("font-family:Arial,sans-serif;font-weight:700;letter-spacing:-6px;font-size:122px;line-height:1.12"), MUTE_D, KSERIF, MUTE_D, MUTE_D))

    def side(n, label, title, brands, nxt):
        rows = ''
        for k, b in enumerate(brands):
            nm = b['name'] if b['upper'] else b['name'].title()
            col = LOOK[b['key']]['light'] if b['key'] != 'snow' else '#FFFFFF'
            rows += (
                '<div style="position:relative;height:300px;display:flex;align-items:center;gap:40px;border-top:1px solid #241e18">'
                '<div style="position:relative;width:260px;height:300px;flex:none;overflow:hidden">%s</div>'
                '<div style="flex:1;min-width:0;display:flex;flex-direction:column;gap:10px">'
                '<span style="%s;font-style:italic;font-size:22px;color:%s">%s <span style="%s;font-style:normal;font-size:14px;color:%s">%s · %s · %s</span></span>'
                '<span style="%s;font-size:52px;line-height:1;color:%s">%s</span>'
                '<span style="%s;font-style:italic;font-size:24px;color:%s">%s</span>'
                '<span style="font-size:17px;color:%s">%s</span></div></div>'
                % (stage_small(b, 260, 300, k), PLAY, BRASS, b['track'], KSANS, MUTE_D, b['type_ko'], b['abv'], b['mark'] + ' — ' + b['mark_ko'],
                   b['font'], col if b['key'] not in ('stac',) else '#E9D2A6', nm, PLAY, IVORY, full_copy(b), MUTE_D, b['ko']))
        return card_frame(n, (
            '<div style="position:absolute;left:80px;right:80px;top:130px;display:flex;flex-direction:column;gap:12px">'
            '<span style="%s;font-style:italic;font-size:28px;color:%s">%s</span>'
            '<h1 style="margin:0;%s;font-weight:400;font-size:54px;line-height:1.25">%s</h1></div>'
            '<div style="position:absolute;left:80px;right:80px;top:310px">%s</div>'
            '<div style="position:absolute;left:80px;right:80px;bottom:60px;text-align:right;font-size:17px;color:%s">%s</div>'
        ) % (PLAY, BRASS, label, KSERIF, title, rows, MUTE_D, nxt))

    c2 = side(2, 'Side A — bold moods <span style="%s;font-style:normal;font-size:17px;color:%s">· 대담한 기분</span>' % (KSANS, MUTE_D),
              '짜릿하고 대담한 기분엔', SIDE_A, '다음 장: 고요하고 따뜻한 기분 →')
    c3 = side(3, 'Side B — quiet moods <span style="%s;font-style:normal;font-size:17px;color:%s">· 고요한 기분</span>' % (KSANS, MUTE_D),
              '고요하고 따뜻한 기분엔', SIDE_B, '다음 장: 마무리 →')
    c4 = card_frame(4, (
        '<div style="position:absolute;left:30px;top:640px;width:1020px;height:560px">%s</div>'
        '<div style="position:absolute;left:0;right:0;top:170px;display:flex;flex-direction:column;align-items:center;gap:18px;text-align:center">'
        '<p style="margin:0;%s;font-style:italic;font-size:36px;color:%s">Every mood has its own song.</p>'
        '<p style="margin:0;font-size:18px;color:%s">모든 기분에는 저마다의 노래가 있어.</p>'
        '<h1 style="margin:26px 0 0;%s">Pour the mood.<br><span style="font-style:italic">Play the moment.</span></h1>'
        '<p style="margin:0;font-size:22px;color:%s">기분을 따르고, 순간을 연주해.</p></div>'
        '<div style="position:absolute;left:80px;right:80px;bottom:56px;text-align:center;font-size:13px;letter-spacing:.2em;color:%s">%s</div>'
    ) % (lineup(1020, 520, .6, 31, photo='n12_card4_pour'), PLAY, IVORY, MUTE_D, gold_text(PLAY + ';font-weight:400;font-size:100px;line-height:1.05'), MUTE_D, MUTE_D,
         ' · '.join(b['name'] for b in SIDE_A + SIDE_B)))
    for n, c in enumerate([c1, c2, c3, c4], 1):
        write('Card_%02d.dc.html' % n, page('카드뉴스 %d' % n, 1080, 1350, c, 'ko'))


def stage_small(b, w, h, seed):
    ph = photo_stage(b, w, h, role='pack')
    if ph:
        return ph
    L = LOOK[b['key']]
    col = L['light'] if b['key'] != 'snow' else '#FFFFFF'
    bh = BOTTLE_H[b['kind']] * .5
    svg = bottle(b, bh)
    bw = float(svg.split('width="')[1].split('"')[0])
    fy = h - 30
    out = glow(w / 2, fy - bh * .5, bh * .85, col, .5)
    if L['fx'] == 'fire':
        out += '<div style="position:absolute;left:10px;top:%spx">%s</div>' % (f(fy - bh * .9), fire(w - 20, bh * .9, seed + 3))
    out += ('<div style="position:absolute;left:%spx;top:%spx;filter:drop-shadow(0 0 16px %s)">%s</div>'
            % (f(w / 2 - bw / 2), f(fy - bh), col + '66', svg))
    if L['fx'] in ('charcoal', 'frost'):
        out += '<div style="position:absolute;left:10px;top:%spx">%s</div>' % (f(fy - bh * .5), smoke(w - 20, bh * .6, '#C7783A' if L['fx'] == 'charcoal' else '#FFFFFF', seed + 5, .7))
    out += '<div style="position:absolute;left:20px;right:20px;top:%spx;height:1px;background:linear-gradient(90deg,transparent,%s,transparent)"></div>' % (f(fy), col)
    return out


# ---------------------------------------------------------------- detail (STACVORE)
def build_detail():
    s = B['stac']
    fg, sub, acc = s['fg'], s['sub'], s['accent']
    cin = "font-family:'Cinzel',serif"
    cor = "font-family:'Cormorant Garamond',serif"

    def sec(no, title, title_ko, body):
        return ('<div style="padding:90px 72px;display:flex;flex-direction:column;gap:34px;border-top:1px solid #241d17">'
                '<div style="display:flex;align-items:baseline;gap:20px"><span style="%s;font-size:16px;letter-spacing:.3em;color:%s">%s</span>'
                '<span style="%s;font-size:30px;letter-spacing:.18em">%s</span><span style="font-size:15px;color:%s">%s</span></div>%s</div>'
                % (cin, acc, no, cin, title, sub, title_ko, body))

    notes = ''.join(
        '<div style="display:flex;gap:30px;padding:24px 0;border-bottom:1px solid #241d17">'
        '<span style="%s;letter-spacing:.2em;font-size:15px;color:%s;width:150px;flex:none">%s <span style="%s;letter-spacing:0;font-size:13px">%s</span></span>'
        '<span style="font-size:19px;line-height:1.6">%s</span></div>' % (cin, acc, k, KSANS, kk, v)
        for k, kk, v in [('NOSE', '향', '진한 피트 연기, 젖은 바위, 바다 소금기'), ('PALATE', '맛', '다크 초콜릿, 구운 오크, 은은한 단맛'),
                         ('FINISH', '여운', '길게 남는 스모키한 여운, 따뜻하고 느리게')])
    craft = ''.join(
        '<div style="display:flex;gap:30px;align-items:flex-start"><span style="%s;font-size:40px;color:%s;width:60px;flex:none;line-height:1">%s</span>'
        '<div style="display:flex;flex-direction:column;gap:8px"><span style="%s;font-size:24px">%s</span>'
        '<span style="font-size:17px;color:%s;line-height:1.7">%s</span></div></div>' % (cin, acc, n, KSERIF, t, sub, d)
        for n, t, d in [('I', '피트로 말리다', '보리를 가마에서 피트 연기로 말려 깊은 스모크 향을 입힙니다.'),
                        ('II', '구리 증류기로 두 번', '구리 단식 증류기에서 두 번 증류해 묵직한 바디를 만듭니다.'),
                        ('III', '버번 캐스크에서 10년', '바닷바람이 닿는 저장고의 버번 캐스크에서 10년, 천천히 호박색으로 익어갑니다.')])
    spec = ''.join('<div style="display:flex;padding:20px 0;border-bottom:1px solid #241d17;font-size:18px">'
                   '<span style="width:200px;color:%s">%s</span><span>%s</span></div>' % (sub, k, v)
                   for k, v in [('종류', '싱글몰트 스카치 위스키 (아일라 스타일)'), ('숙성', '10년 · 버번 캐스크'), ('도수', LIQUOR['stac']['abv']), ('가격', LIQUOR['stac']['price']),
                                ('용량', LIQUOR['stac']['vol']), ('원재료', LIQUOR['stac']['ingr']), ('추천 음용법', LIQUOR['stac']['serve'])])
    # charcoal close-up band (ref 04): bottle lying diagonally on charcoal, cropped
    # the v1 charcoal shot has a blank label (code label no longer drawn): use the printed tube shot until GPT re-sends n08
    import hashlib
    n08 = os.path.join(ROOT, 'assets', 'nocturne', 'n08_stac_charcoal.jpg')
    old = os.path.exists(n08) and hashlib.md5(open(n08, 'rb').read()).hexdigest() == '191f6df74b2a2f8639a9bb5526ef6cf3'
    cph = photo_box('nocturne', 'n13_stac_tube', 860, 520, '50% 66%', False) if old else photo_box('nocturne', 'n08_stac_charcoal', 860, 520, '50% 50%', False)
    close = ('<div style="position:relative;height:520px;overflow:hidden;background:#080706">'
             + (cph or (glow(600, 120, 360, '#C7783A', .35)
             + '<div style="position:absolute;left:-40px;top:300px">%s</div>' % charcoal(960, 240, 17)
             + '<div style="position:absolute;left:120px;top:-140px;transform:rotate(-58deg);transform-origin:center;filter:drop-shadow(0 30px 40px rgba(0,0,0,.8))">%s</div>' % bottle(s, 760)
             + '<div style="position:absolute;left:560px;top:30px">%s</div>' % glass('rocks', '#B8692A', 170, '#E7B070', True)
             + '<div style="position:absolute;left:0;top:200px">%s</div>' % smoke(860, 320, '#C7783A', 23, .5)))
             + '</div><div style="padding:44px 72px 10px;display:flex;flex-direction:column;align-items:center;gap:8px;text-align:center">'
               '<span style="%s;font-style:italic;font-size:36px;color:%s">Warm, slow, and deeply smoky.</span>'
               '<span style="font-size:15px;color:%s">따뜻하고, 느리고, 깊게 스모키하게.</span></div>' % (cor, fg, sub))
    root = (
        '<div style="width:860px;box-sizing:border-box;background:#060504;color:%(fg)s;%(ks)s">'
        '<div style="position:relative;height:1180px;overflow:hidden;background:radial-gradient(90%% 70%% at 50%% 60%%,#21160E 0%%,#060504 75%%)">'
        '<div style="position:absolute;left:0;top:340px;width:860px;height:760px">%(stage)s</div>'
        '<div style="position:absolute;left:0;right:0;top:60px;display:flex;flex-direction:column;align-items:center;gap:18px;text-align:center">'
        '<span style="font-size:13px;letter-spacing:.34em;color:%(sub)s">NOCTURNE &amp; CO. · SIDE B · TRACK B3<span style="letter-spacing:.04em"> · B면 3번</span></span>'
        '<h1 style="margin:0;%(gt)s">STACVORE</h1>'
        '<span style="%(cor)s;font-style:italic;font-size:24px;color:%(sub)s">Single Malt Scotch Whisky · Aged 10 Years</span>'
        '<span style="font-size:15px;color:%(sub)s">싱글몰트 스카치 위스키 · 10년 숙성 · 46%% ABV · 700ML</span></div></div>'
        '<div style="padding:30px 72px 110px;display:flex;flex-direction:column;gap:20px;align-items:center;text-align:center">'
        '<p style="margin:0;%(cor)s;font-style:italic;font-size:50px;line-height:1.15">Pick a night. Any night.</p>'
        '<p style="margin:0;font-size:18px;color:%(sub)s">아무 밤이나 골라봐.</p></div>'
        '%(s1)s%(close)s%(s2)s%(s3)s%(s4)s'
        '<div style="padding:100px 72px 70px;display:flex;flex-direction:column;align-items:center;gap:22px;border-top:1px solid #241d17;text-align:center">'
        '%(wm)s<p style="margin:20px 0 0;font-size:13px;line-height:1.7;color:%(sub)s;max-width:620px">%(notice)s</p></div>'
        '</div>') % dict(
        fg=fg, sub=sub, ks=KSANS, cor=cor, stage=stage(s, 860, 760, 1.15, seed=13, role='hero'),
        gt=gold_text(cin + ';font-weight:400;font-size:96px;letter-spacing:.1em;line-height:1'),
        s1=sec('01', 'NAME', '이름', '<div style="display:flex;flex-direction:column;gap:18px"><span style="%s;font-size:44px">Stac + Mhòr</span>'
               '<p style="margin:0;font-size:18px;line-height:1.85;color:%s">게일어로 \'바위 기둥\'과 \'거대한\'. 거친 파도를 맞으면서도 수백 년을 홀로 서 있는 '
               '바위 기둥처럼, 오래 견딘 시간만큼 묵직한 한 잔을 지향합니다.</p></div>' % (cin, sub)),
        close=close,
        s2=sec('02', 'TASTING NOTES', '테이스팅 노트', '<div>%s</div>' % notes),
        s3=sec('03', 'CRAFT', '만드는 법', '<div style="display:flex;flex-direction:column;gap:34px">%s</div>' % craft),
        s4=sec('04', 'SPEC', '제품 정보', '<div>%s</div>' % spec),
        wm=wordmark(30, fg, acc), notice=NOTICE)
    write('Detail_Stacvore.dc.html', page('STACVORE 상세페이지', 860, DETAIL_H, root, 'ko', '#060504'))


# ---------------------------------------------------------------- landing
def build_landing():
    css = ('.lp-wrap{display:flex;flex-wrap:wrap;gap:56px;align-items:center}.lp-side{flex:1 1 480px;min-width:0}'
           # hero line-up: one row of six, scaled down with the viewport; two rows of three on phones
           '.lp-line{position:relative;height:500px;margin-top:56px}'
           '.lp-line .row6{position:absolute;left:50%;top:0;width:1200px;height:500px;transform:translateX(-50%) scale(1);transform-origin:top center}'
           '.lp-line .row3{display:none}'
           '@media (max-width:1260px){.lp-line{height:400px}.lp-line .row6{transform:translateX(-50%) scale(.8)}}'
           '@media (max-width:1000px){.lp-line{height:310px}.lp-line .row6{transform:translateX(-50%) scale(.62)}}'
           '@media (max-width:820px){.lp-line{height:auto}.lp-line .row6{display:none}'
           '.lp-line .row3{display:block;position:relative;left:50%;width:600px;height:420px;margin-left:-300px}}'
           '@media (max-width:640px){.lp-line .row3{transform:scale(.6);transform-origin:top center;margin-bottom:-168px}'
           '.lp-h1{font-size:54px !important}}'
           '.lp-nav a{white-space:nowrap}'
           # featured STACVORE scene: fixed 560x640 drawing, scaled to the column on narrow screens
           '.lp-feat{flex:0 1 560px;min-width:0;width:100%;position:relative;height:640px;overflow:hidden}'
           '.lp-feat-in{position:absolute;left:50%;top:0;width:560px;height:640px;transform:translateX(-50%);transform-origin:top center}'
           '@media (max-width:640px){.lp-pad{padding-left:20px !important;padding-right:20px !important}'
           '.lp-feat{height:400px}.lp-feat-in{transform:translateX(-50%) scale(.62)}.lp-tile-in{transform:scale(.84)}.lp-feat-h{font-size:52px !important;letter-spacing:.06em !important}.lp-side p{font-size:16px !important}.lp-side p:first-of-type{font-size:34px !important}}')
    tiles = ''
    for k, b in enumerate(SIDE_A + SIDE_B):
        L = LOOK[b['key']]
        col = L['light'] if b['key'] != 'snow' else '#FFFFFF'
        nm = b['name'] if b['upper'] else b['name'].title()
        tiles += (
            '<div style="flex:1 1 380px;min-width:0;background:radial-gradient(100%% 80%% at 50%% 40%%,%s 0%%,#0A0808 75%%);'
            'border:1px solid #1E1A16;display:flex;flex-direction:column">'
            '%s'
            '<div style="padding:28px 32px 36px;display:flex;flex-direction:column;gap:10px">'
            '<span style="font-size:12px;letter-spacing:.26em;color:%s">%s · %s · %s</span>'
            '<span style="%s;font-size:40px;line-height:1;color:%s">%s</span>'
            '<span style="%s;font-style:italic;font-size:21px;color:%s">%s</span>'
            '<span style="font-size:15px;color:%s">%s</span>'
            '<div style="margin-top:8px;padding-top:14px;border-top:1px solid #2A2420;display:flex;justify-content:space-between;align-items:baseline;gap:12px">'
            '<span style="font-size:14px;letter-spacing:.08em;color:%s">%s · %s</span><span style="font-size:22px;font-weight:700;color:%s">%s</span></div></div></div>'
            % (_mix(col, '#0A0808', .16), lineup_photo(b, k), MUTE_D, b['track'], b['type_ko'], b['abv'],
               b['font'], col if b['key'] != 'stac' else '#E9D2A6', nm, PLAY, IVORY, full_copy(b), MUTE_D, b['ko'],
               MUTE_D, LIQUOR[b['key']]['abv'], LIQUOR[b['key']]['vol'], IVORY, LIQUOR[b['key']]['price']))
    s = B['stac']
    root = (
        '<div style="width:100%%;box-sizing:border-box;background:#070606;color:%(iv)s;%(ks)s;overflow:hidden">'
        '<div style="display:flex;flex-wrap:wrap;gap:16px;justify-content:space-between;align-items:center;padding:28px 64px;border-bottom:1px solid #1A1714">'
        '%(wm)s<div class="lp-nav" style="display:flex;flex-wrap:wrap;gap:12px 28px;font-size:14px;letter-spacing:.16em">'
        '<a href="#lineup">LINE-UP</a><a href="#manifesto">MANIFESTO</a><a href="#stacvore">STACVORE</a></div></div>'
        '<div style="position:relative;overflow:hidden;padding:90px 0 40px;background:radial-gradient(80%% 70%% at 50%% 75%%,#1E1710 0%%,#070606 70%%)">'
        '<div style="position:relative;display:flex;flex-direction:column;align-items:center;gap:18px;text-align:center;padding:0 24px">'
        '<span style="font-size:14px;letter-spacing:.38em;color:%(md)s">SIX MOODS · ONE HOUSE<span style="letter-spacing:.04em"> · 여섯 기분, 하나의 집</span></span>'
        '<h1 class="lp-h1" style="margin:0;%(gt)s">Pour the mood. <span style="font-style:italic">Play the moment.</span></h1>'
        '<p style="margin:0;font-size:20px;color:%(md)s">기분을 따르고, 순간을 연주해. · '
        '<span style="%(pl)s;font-style:italic;color:%(iv)s">Every mood has its own song.</span> — 모든 기분에는 저마다의 노래가 있어.</p>'
        '<a href="#lineup" style="margin-top:8px;padding:18px 38px;border:1px solid %(br)s;color:%(br)s;font-size:14px;letter-spacing:.24em">라인업 보기</a></div>'
        '<div class="lp-line"><div class="row6">%(lineup)s</div>'
        '<div class="row3">%(rowa)s</div><div class="row3">%(rowb)s</div></div></div>'
        '<div id="lineup" class="lp-pad" style="padding:110px 64px;display:flex;flex-direction:column;gap:50px">'
        '<div style="display:flex;flex-direction:column;gap:12px;align-items:center;text-align:center">'
        '<span style="font-size:13px;letter-spacing:.36em;color:%(br)s">LINE-UP<span style="letter-spacing:.04em"> · 라인업</span></span>'
        '<h2 style="margin:0;%(ksr)s;font-weight:400;font-size:50px">여섯 개의 술, 여섯 개의 곡</h2></div>'
        '<div style="display:flex;flex-wrap:wrap;gap:20px">%(tiles)s</div></div>'
        '<div id="manifesto" class="lp-pad" style="position:relative;padding:150px 64px;overflow:hidden;display:flex;flex-direction:column;gap:34px;align-items:center;text-align:center;'
        'background:radial-gradient(60%% 80%% at 50%% 50%%,#1A120B 0%%,#070606 75%%)">'
        '<div style="position:absolute;left:50%%;top:40px;margin-left:-500px;opacity:.6">%(msmoke)s</div>'
        '<span style="position:relative;font-size:13px;letter-spacing:.36em;color:%(br)s">MANIFESTO<span style="letter-spacing:.04em"> · 선언문</span></span>'
        '<p style="position:relative;margin:0;%(ksr)s;font-size:44px;line-height:1.55;max-width:900px">술은 밤에만 마시는 게 아니라,<br>기분이 있는 순간마다 '
        '<span style="%(pl)s;font-style:italic;color:#E7C58E">연주</span>하는 것.</p>'
        '<p style="position:relative;margin:0;font-size:18px;line-height:1.9;color:%(md)s;max-width:680px">NOCTURNE(야상곡)은 밤의 곡이지만, 서정적인 음악 그 자체를 뜻하기도 합니다. '
        '우리는 기분마다 다른 곡을 한 잔에 담습니다.</p></div>'
        '<div id="stacvore" class="lp-wrap lp-pad" style="padding:120px 64px;background:#060504">'
        '<div class="lp-feat"><div class="lp-feat-in">%(sstage)s</div></div>'
        '<div class="lp-side" style="display:flex;flex-direction:column;gap:24px">'
        '<span style="font-size:13px;letter-spacing:.34em;color:%(br)s">FEATURED · SIDE B · TRACK B3<span style="letter-spacing:.04em"> · 추천 · B면 3번 트랙</span></span>'
        '<h2 class="lp-feat-h" style="margin:0;%(sgt)s">STACVORE</h2>'
        '<p style="margin:0;font-family:\'Cormorant Garamond\',serif;font-style:italic;font-size:46px;line-height:1.15">Pick a night. Any night.</p>'
        '<p style="margin:0;font-size:18px;color:%(ssub)s;line-height:1.8">아무 밤이나 골라봐. 게일어로 \'거대한 바위 기둥\'. 피트 연기, 바다 소금기, '
        '다크 초콜릿. 따뜻하고, 느리고, 깊게 스모키하게.</p></div></div>'
        '<div style="padding:80px 64px 60px;display:flex;flex-direction:column;gap:22px;border-top:1px solid #1A1714">'
        '<div style="display:flex;flex-wrap:wrap;gap:20px;justify-content:space-between;align-items:baseline">%(wm2)s'
        '<span style="%(pl)s;font-style:italic;font-size:22px;color:%(br)s">Pour the mood. Play the moment. '
        '<span style="%(ks)s;font-style:normal;font-size:15px;color:%(md)s">— 기분을 따르고, 순간을 연주해.</span></span></div>'
        '<p style="margin:0;font-size:13px;color:%(md)s;line-height:1.7">%(notice)s</p></div>'
        '</div>') % dict(
        iv=IVORY, md=MUTE_D, br=BRASS, ks=KSANS, ksr=KSERIF, pl=PLAY, wm=wordmark(26), wm2=wordmark(34),
        lineup=lineup(1200, 440, .78, 41), rowa=lineup(600, 380, .78, 42, brands=SIDE_A), rowb=lineup(600, 380, .78, 43, brands=SIDE_B), tiles=tiles, msmoke=smoke(1000, 380, '#C7783A', 44, .5, 9),
        gt=gold_text(PLAY + ';font-weight:400;font-size:92px;line-height:1.05'),
        sstage=stage(s, 560, 640, 1.0, seed=29), sgt=gold_text("font-family:'Cinzel',serif;font-weight:400;font-size:84px;letter-spacing:.1em;line-height:1"),
        ssub=s['sub'], notice=NOTICE)
    write('Landing.dc.html', page('NOCTURNE &amp; CO. 랜딩페이지', 1440, LANDING_H, root, 'ko', '#070606', css))


def lineup_photo(b, seed):
    """Line-up card picture: the product's own square scene photo, whole (owner 2026-12-10: real backgrounds,
    nothing cut off at top or bottom); the drawn stage only when no photo exists."""
    url = find_photo('nocturne', N_PHOTO[b['key']])
    if url:
        return '<div role="img" aria-label="%s" style="aspect-ratio:1;background:#000 url(%s) center/cover"></div>' % (b['name'], url)
    return '<div style="position:relative;height:340px;overflow:hidden">%s</div>' % stage_small_wide(b, seed)


def stage_small_wide(b, seed):
    return '<div class="lp-tile-in" style="position:absolute;left:50%%;margin-left:-200px;top:0;width:400px;height:340px;transform-origin:top center">%s</div>' % stage(b, 400, 340, .55, seed=seed + 60, role='pack')


DETAIL_H = 4387
LANDING_H = 4224


def main():
    # product banners are now the promo banners (generators/promo/build.py -> Promo_*.dc.html)
    # main banner and card news are now promo-style (generators/promo/cards.py)
    build_detail()
    build_landing()
    print('wrote canvases/nocturne (cinematic)')


if __name__ == '__main__':
    main()
