"""SVG still-life objects for the MUON canvas (ceramics, candle, stones, lamp)."""
import math
import os
import random
import sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "common"))
from photo import cylinder, photo_img  # noqa: E402

_n = [0]


def uid():
    _n[0] += 1
    return 'm%d' % _n[0]


def _r(x):
    s = '%.1f' % x
    return s[:-2] if s.endswith('.0') else s


# glaze sets: light, dark, well, rim, speck
GLAZE = {
    'cream': ('#EEE7DA', '#D8CEBA', '#E3DAC8', '#B08A6B', '#6B5340'),
    'sage': ('#CDD2C2', '#AAB3A1', '#BAC1AF', '#8A9580', '#4E5846'),
    'clay': ('#D9AA8E', '#BC8264', '#C99276', '#8E5538', '#5A3320'),
    'chalk': ('#F5F2EB', '#E1DBCE', '#E9E4D8', '#C8BFAE', '#8A8070'),
}
CHALK = ('#F7F4EE', '#E9E4DA', '#C5BDAF')
COPPER = ('#E6AD86', '#B5714A', '#7B472B')
GREIGE = ('#E8E2D6', '#D0C8B9', '#A79E8E')
CHAR = ('#4C4742', '#37332F', '#1E1B18')

SHADOW = '#2A2218'


def _hgrad(i, c, stops=(0, .45, 1)):
    return ('<linearGradient id="%sg" x1="0" y1="0" x2="1" y2="0">'
            '<stop offset="%s" stop-color="%s"/><stop offset="%s" stop-color="%s"/>'
            '<stop offset="%s" stop-color="%s"/></linearGradient>'
            % (i, stops[0], c[0], stops[1], c[1], stops[2], c[2]))


def _soft_shadow(i, rx=46, ry=7, cx=60, cy=0, op=.30):
    d = ('<radialGradient id="%ss" cx="50%%" cy="50%%" r="50%%">'
         '<stop offset="0" stop-color="%s" stop-opacity="%s"/>'
         '<stop offset="1" stop-color="%s" stop-opacity="0"/></radialGradient>'
         % (i, SHADOW, op, SHADOW))
    b = '<ellipse cx="%s" cy="%s" rx="%s" ry="%s" fill="url(#%ss)"/>' % (_r(cx), _r(cy), _r(rx), _r(ry), i)
    return d, b


def _grain(rng, n, x0, y0, x1, y1, clip, color='#6B5E4C', rmax=1.0, op=(.10, .30)):
    out = []
    for _ in range(n):
        x = x0 + rng.random() * (x1 - x0)
        y = y0 + rng.random() * (y1 - y0)
        out.append('<circle cx="%s" cy="%s" r="%s" fill="%s" opacity="%s"/>' % (
            _r(x), _r(y), _r(.4 + rng.random() * rmax), color, _r(op[0] + rng.random() * (op[1] - op[0]))))
    return '<g clip-path="url(#%s)">%s</g>' % (clip, ''.join(out))


# ---------------------------------------------------------------- top-down

def _specks(rng, n, sp, inside, box=(15, 15, 195, 195), rmax=1.2, op=(.25, .8)):
    out = []
    tries = 0
    while len(out) < n and tries < n * 30:
        tries += 1
        x = box[0] + rng.random() * (box[2] - box[0])
        y = box[1] + rng.random() * (box[3] - box[1])
        if not inside(x, y):
            continue
        out.append('<circle cx="%s" cy="%s" r="%s" fill="%s" opacity="%s"/>' % (
            _r(x), _r(y), _r(.5 + rng.random() * rmax), sp, _r(op[0] + rng.random() * (op[1] - op[0]))))
    return ''.join(out)


def plate_top(glaze='cream', seed=1, well=.68, n=80, deep=False):
    """Top-down plate or bowl. viewBox 210x210, centre (105,105)."""
    L, D, W, rim, sp = GLAZE[glaze]
    i = uid()
    rng = random.Random(seed)
    defs = (
        '<radialGradient id="%sa" cx="38%%" cy="33%%" r="85%%"><stop offset="0" stop-color="%s"/><stop offset="1" stop-color="%s"/></radialGradient>'
        '<radialGradient id="%sb" cx="50%%" cy="50%%" r="50%%"><stop offset=".78" stop-color="%s" stop-opacity=".32"/><stop offset="1" stop-color="%s" stop-opacity="0"/></radialGradient>'
        % (i, L, D, i, SHADOW, SHADOW))
    if deep:
        defs += ('<radialGradient id="%sc" cx="62%%" cy="66%%" r="75%%"><stop offset="0" stop-color="%s"/><stop offset=".6" stop-color="%s"/><stop offset="1" stop-color="%s"/></radialGradient>'
                 % (i, L, W, D))
    else:
        defs += ('<radialGradient id="%sc" cx="55%%" cy="58%%" r="70%%"><stop offset="0" stop-color="%s"/><stop offset="1" stop-color="%s"/></radialGradient>'
                 % (i, W, L))
    wr = 92 * well
    body = (
        '<circle cx="111" cy="114" r="96" fill="url(#%sb)"/>'
        '<circle cx="105" cy="105" r="92" fill="url(#%sa)"/>'
        '<circle cx="105" cy="105" r="90.5" fill="none" stroke="%s" stroke-width="3" opacity=".9"/>'
        '<circle cx="105" cy="105" r="%s" fill="url(#%sc)"/>'
        '<circle cx="105" cy="105" r="%s" fill="none" stroke="%s" stroke-opacity=".12" stroke-width="1.6"/>'
        % (i, i, rim, _r(wr), i, _r(wr), SHADOW))
    if deep:
        body += ('<circle cx="105" cy="105" r="%s" fill="none" stroke="%s" stroke-opacity=".07" stroke-width="1.2"/>'
                 '<circle cx="105" cy="105" r="%s" fill="none" stroke="%s" stroke-opacity=".06" stroke-width="1.2"/>'
                 % (_r(wr * .62), SHADOW, _r(wr * .3), SHADOW))

    def inside(x, y):
        return (x - 105) ** 2 + (y - 105) ** 2 < 87 ** 2
    body += _specks(rng, n, sp, inside)
    return dict(defs=defs, body=body, w=210, h=210, base=210)


def quatrefoil(glaze='cream', seed=2, n=80, deep=False):
    """Four-lobed dish seen from above. viewBox 210x210."""
    L, D, W, rim, sp = GLAZE[glaze]
    i = uid()
    rng = random.Random(seed)
    cs = [(65, 65), (145, 65), (65, 145), (145, 145)]

    def shapes(fill, extra=''):
        s = ''.join('<circle cx="%d" cy="%d" r="50" fill="%s" %s/>' % (x, y, fill, extra) for x, y in cs)
        s += '<rect x="65" y="65" width="80" height="80" fill="%s" %s/>' % (fill, extra)
        return s
    defs = (
        '<radialGradient id="%sa" gradientUnits="userSpaceOnUse" cx="80" cy="72" r="150"><stop offset="0" stop-color="%s"/><stop offset="1" stop-color="%s"/></radialGradient>'
        % (i, L, D))
    if deep:
        defs += ('<radialGradient id="%sc" gradientUnits="userSpaceOnUse" cx="118" cy="122" r="90"><stop offset="0" stop-color="%s"/><stop offset=".65" stop-color="%s"/><stop offset="1" stop-color="%s"/></radialGradient>'
                 % (i, L, W, D))
    else:
        defs += ('<radialGradient id="%sc" gradientUnits="userSpaceOnUse" cx="115" cy="118" r="95"><stop offset="0" stop-color="%s"/><stop offset="1" stop-color="%s"/></radialGradient>'
                 % (i, W, L))
    body = ''
    for off, op in ((10, .07), (7, .09), (4, .11)):
        body += '<g transform="translate(%d %d)" opacity="%s">%s</g>' % (off, off + 3, op, shapes(SHADOW))
    body += shapes('none', 'stroke="%s" stroke-width="6"' % rim)
    body += shapes('url(#%sa)' % i)
    body += ('<g transform="translate(105 105) scale(.62) translate(-105 -105)">%s%s</g>'
             % (shapes('none', 'stroke="%s" stroke-opacity=".14" stroke-width="3"' % SHADOW), shapes('url(#%sc)' % i)))

    def inside(x, y):
        for cx, cy in cs:
            if (x - cx) ** 2 + (y - cy) ** 2 < 46 ** 2:
                return True
        return 65 <= x <= 145 and 65 <= y <= 145
    body += _specks(rng, n, sp, inside)
    return dict(defs=defs, body=body, w=210, h=210, base=210)


# --------------------------------------------------------------- side view

def vase_tall(c=CHALK, seed=3):
    """Tall flared vase. viewBox 120x360, base y=352."""
    i = uid()
    rng = random.Random(seed)
    d = ('M38 350 C34 300 35 240 41 205 C46 160 36 80 30 22 L90 22 C84 80 74 160 79 205 '
         'C85 240 86 300 82 350 Q60 358 38 350 Z')
    sd, sb = _soft_shadow(i, 50, 7, 66, 352)
    defs = (_hgrad(i, c) + sd +
            '<clipPath id="%sc"><path d="%s"/></clipPath>' % (i, d) +
            '<linearGradient id="%sr" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="%s"/><stop offset="1" stop-color="%s"/></linearGradient>' % (i, c[2], c[1]))
    body = (sb +
            '<path d="%s" fill="url(#%sg)"/>' % (d, i) +
            _grain(rng, 70, 28, 22, 92, 352, i + 'c') +
            '<ellipse cx="60" cy="22" rx="30" ry="6.5" fill="url(#%sr)"/>' % i +
            '<ellipse cx="60" cy="22" rx="30" ry="6.5" fill="none" stroke="#fff" stroke-opacity=".5" stroke-width="1"/>')
    body += cylinder(d, 28, 92, 22, 352, 'ceramic', '#ffffff', .55)
    return dict(defs=defs, body=body, w=120, h=360, base=352)


def bottle(c=CHALK, seed=4):
    """Round-bellied bottle vase. viewBox 130x200, base y=183."""
    i = uid()
    rng = random.Random(seed)
    d = ('M52 20 C52 50 52 60 40 78 C15 105 12 150 38 176 Q65 189 92 176 '
         'C118 150 115 105 90 78 C78 60 78 50 78 20 Z')
    sd, sb = _soft_shadow(i, 46, 6, 70, 182)
    defs = (_hgrad(i, c, (0, .4, 1)) + sd +
            '<clipPath id="%sc"><path d="%s"/></clipPath>' % (i, d))
    body = (sb +
            '<path d="%s" fill="url(#%sg)"/>' % (d, i) +
            _grain(rng, 55, 12, 20, 118, 184, i + 'c') +
            '<ellipse cx="65" cy="20" rx="13" ry="4" fill="%s"/>' % c[2] +
            '<ellipse cx="65" cy="20" rx="13" ry="4" fill="none" stroke="#fff" stroke-opacity=".5" stroke-width=".8"/>')
    body += cylinder(d, 12, 118, 20, 184, 'ceramic', '#ffffff', .55)
    return dict(defs=defs, body=body, w=130, h=200, base=183)


def bowl_side(c=GREIGE, seed=5, rim='#B08A6B'):
    """Bowl seen from the side. viewBox 220x110, base y=106."""
    i = uid()
    rng = random.Random(seed)
    d = 'M10 20 C14 70 60 100 110 100 C160 100 206 70 210 20 Z'
    sd, sb = _soft_shadow(i, 100, 7, 116, 106)
    defs = (_hgrad(i, c, (0, .4, 1)) + sd +
            '<clipPath id="%sc"><path d="%s"/></clipPath>' % (i, d))
    body = (sb +
            '<rect x="84" y="96" width="52" height="10" rx="2" fill="%s"/>' % c[2] +
            '<path d="%s" fill="url(#%sg)"/>' % (d, i) +
            '<path d="M12 28 C70 40 150 40 208 28" fill="none" stroke="%s" stroke-width="2" opacity=".75"/>' % rim +
            _grain(rng, 55, 10, 24, 210, 100, i + 'c', color='#5E4C3C') +
            '<ellipse cx="110" cy="20" rx="100" ry="11" fill="%s"/>' % c[2] +
            '<ellipse cx="110" cy="21" rx="92" ry="8" fill="%s" opacity=".55"/>' % c[1])
    body += cylinder(d, 10, 210, 20, 100, 'ceramic', '#ffffff', .5)
    return dict(defs=defs, body=body, w=220, h=110, base=106)


def tumbler(c=GREIGE, seed=6):
    """Mug / tumbler with handle. viewBox 110x115, base y=106."""
    i = uid()
    rng = random.Random(seed)
    d = 'M18 12 L82 12 L76 100 Q50 107 24 100 Z'
    sd, sb = _soft_shadow(i, 44, 6, 52, 106)
    defs = (_hgrad(i, c, (0, .4, 1)) + sd +
            '<clipPath id="%sc"><path d="%s"/></clipPath>' % (i, d))
    body = (sb +
            '<path d="M80 30 C106 30 106 76 78 78" fill="none" stroke="%s" stroke-width="8" stroke-linecap="round"/>' % c[1] +
            '<path d="%s" fill="url(#%sg)"/>' % (d, i) +
            _grain(rng, 30, 18, 12, 82, 104, i + 'c', color='#5E4C3C') +
            '<ellipse cx="50" cy="12" rx="32" ry="6" fill="%s"/>' % c[2])
    body += cylinder(d, 18, 82, 12, 104, 'ceramic', '#ffffff', .55)
    return dict(defs=defs, body=body, w=110, h=115, base=106)


def candle(c=COPPER, lit=True, label='STILL', label_color='#F4E4D2', glow=True):
    """Candle in a vessel. viewBox 160x220, base y=204."""
    i = uid()
    sd, sb = _soft_shadow(i, 70, 8, 86, 204, .34)
    defs = (_hgrad(i, c, (0, .42, 1)) + sd +
            '<radialGradient id="%sw" cx="50%%" cy="50%%" r="50%%"><stop offset="0" stop-color="#F6BE72" stop-opacity=".55"/><stop offset="1" stop-color="#F6BE72" stop-opacity="0"/></radialGradient>'
            '<linearGradient id="%sf" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#F2AE55"/><stop offset=".7" stop-color="#FFE7B0"/><stop offset="1" stop-color="#FFFBEA"/></linearGradient>'
            '<linearGradient id="%sr" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="%s"/><stop offset="1" stop-color="%s"/></linearGradient>'
            % (i, i, i, c[0], c[1]))
    body = ''
    if lit and glow:
        body += '<circle cx="80" cy="42" r="78" fill="url(#%sw)"/>' % i
    body += sb
    body += '<path d="M20 72 L20 196 A60 9 0 0 0 140 196 L140 72 Z" fill="url(#%sg)"/>' % i
    body += '<rect x="31" y="82" width="9" height="108" rx="4.5" fill="#fff" opacity=".16"/>'
    body += '<ellipse cx="80" cy="72" rx="60" ry="11" fill="url(#%sr)"/>' % i
    body += '<ellipse cx="80" cy="73" rx="53" ry="8.6" fill="#EFE6D3"/>'
    body += '<ellipse cx="80" cy="74" rx="53" ry="8.6" fill="none" stroke="%s" stroke-opacity=".25" stroke-width="1"/>' % SHADOW
    body += '<path d="M80 73 L80 56" stroke="%s" stroke-width="2" stroke-linecap="round"/>' % SHADOW
    if lit:
        body += '<path d="M80 22 C88 36 91 47 80 57 C69 47 72 36 80 22 Z" fill="url(#%sf)"/>' % i
    if label:
        body += ('<text x="80" y="140" text-anchor="middle" font-family="Cormorant Garamond, serif" '
                 'font-size="16" letter-spacing="5" fill="%s">%s</text>' % (label_color, label))
    body += cylinder('M20 72 L20 196 A60 9 0 0 0 140 196 L140 72 Z', 20, 140, 72, 205, 'metal', '#FFD9A8', .75)
    return dict(defs=defs, body=body, w=160, h=220, base=204)


def stones(seed=7):
    """Stack of three pebbles. viewBox 150x150, base y=144."""
    i = uid()
    sd, sb = _soft_shadow(i, 72, 8, 84, 144, .32)
    defs = sd
    cols = [('#C9C1B3', '#8F8678'), ('#D9D2C5', '#A39A8A'), ('#E4DED2', '#B3AA9B')]
    for k, (a, b) in enumerate(cols):
        defs += ('<linearGradient id="%sp%d" x1=".2" y1="0" x2=".8" y2="1"><stop offset="0" stop-color="%s"/><stop offset="1" stop-color="%s"/></linearGradient>'
                 % (i, k, a, b))
    body = (sb +
            '<ellipse cx="75" cy="118" rx="64" ry="26" fill="url(#%sp0)"/>' % i +
            '<ellipse cx="80" cy="89" rx="46" ry="19" transform="rotate(-6 80 89)" fill="url(#%sp1)"/>' % i +
            '<ellipse cx="76" cy="65" rx="30" ry="14" transform="rotate(5 76 65)" fill="url(#%sp2)"/>' % i)
    return dict(defs=defs, body=body, w=150, h=150, base=144)


def lamp(base=GREIGE, lit=True, glow=True):
    """Table lamp with linen shade. viewBox 260x400, base y=374."""
    i = uid()
    sd, sb = _soft_shadow(i, 70, 9, 140, 374, .4)
    defs = (_hgrad(i, base, (0, .4, 1)) + sd +
            '<radialGradient id="%sw" cx="50%%" cy="50%%" r="50%%"><stop offset="0" stop-color="#F6BE72" stop-opacity=".55"/><stop offset="1" stop-color="#F6BE72" stop-opacity="0"/></radialGradient>'
            '<linearGradient id="%sh" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#FBE3B0"/><stop offset="1" stop-color="#F1B865"/></linearGradient>'
            % (i, i))
    body = ''
    if lit and glow:
        body += '<circle cx="130" cy="112" r="200" fill="url(#%sw)"/>' % i
    body += sb
    body += '<rect x="122" y="168" width="16" height="34" fill="%s"/>' % base[2]
    body += ('<path d="M130 196 C80 205 62 270 76 330 C82 362 100 374 130 374 C160 374 178 362 184 330 '
             'C198 270 180 205 130 196 Z" fill="url(#%sg)"/>' % i)
    body += '<path d="M60 40 L30 170 A100 14 0 0 0 230 170 L200 40 Z" fill="url(#%sh)"/>' % i
    body += '<ellipse cx="130" cy="40" rx="70" ry="10" fill="#FFF0CE"/>'
    body += '<ellipse cx="130" cy="40" rx="70" ry="10" fill="none" stroke="#fff" stroke-opacity=".5" stroke-width="1"/>'
    body += cylinder('M130 196 C80 205 62 270 76 330 C82 362 100 374 130 374 C160 374 178 362 184 330 C198 270 180 205 130 196 Z', 66, 194, 196, 374, 'ceramic', '#FFD9A8', .9)
    body += cylinder('M60 40 L30 170 A100 14 0 0 0 230 170 L200 40 Z', 30, 230, 40, 184, 'paper', '#ffffff', .6)
    return dict(defs=defs, body=body, w=260, h=400, base=374)


# --------------------------------------------------------------- scene

class Scene:
    def __init__(self, w, h):
        self.w, self.h = w, h
        self.defs = []
        self.parts = []

    def raw(self, defs='', body=''):
        if defs:
            self.defs.append(defs)
        if body:
            self.parts.append(body)

    def side(self, obj, cx, ground_y, s=1.0):
        """Place a side-view object: centred on cx, resting on ground_y."""
        self.defs.append(obj['defs'])
        x = cx - obj['w'] / 2 * s
        y = ground_y - obj['base'] * s
        self.parts.append('<g transform="translate(%s %s) scale(%s)">%s</g>' % (_r(x), _r(y), _r(s), obj['body']))

    def top(self, obj, cx, cy, size, rot=0):
        """Place a top-down object: centred on (cx, cy), `size` px across."""
        self.defs.append(obj['defs'])
        s = size / obj['w']
        tr = 'translate(%s %s)' % (_r(cx), _r(cy))
        if rot:
            tr += ' rotate(%s)' % rot
        tr += ' scale(%s) translate(%s %s)' % (_r(s), _r(-obj['w'] / 2), _r(-obj['h'] / 2))
        self.parts.append('<g transform="%s">%s</g>' % (tr, obj['body']))

    def svg(self, style, label=None):
        ph = getattr(self, 'photo', None)
        if ph:
            img = photo_img(ph[0], ph[1], style + ';aspect-ratio:%d/%d' % (self.w, self.h), label, ph[2], **(ph[3] if len(ph) > 3 else {}))
            if img:
                return img
        a = 'aria-hidden="true"' if not label else 'role="img" aria-label="%s"' % label
        return ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d" style="%s" %s>'
                '<defs>%s</defs>%s</svg>' % (self.w, self.h, style, a, ''.join(self.defs), ''.join(self.parts)))


# --------------------------------------------------------------- icons

ICONS = {
    'bowl': '<path d="M3 10h18c-.4 5.2-4 8.5-9 8.5S3.4 15.2 3 10z"/><path d="M8 20.5h8"/>',
    'plate': '<ellipse cx="12" cy="13" rx="10" ry="4.5"/><ellipse cx="12" cy="13" rx="5.5" ry="2"/>',
    'cup': '<path d="M5 6h12l-1.2 12.5a2 2 0 0 1-2 1.5H8.2a2 2 0 0 1-2-1.5z"/><path d="M17.5 9c3 0 3 6 0 6"/>',
    'candle': '<rect x="6" y="10" width="12" height="10" rx="1.5"/><path d="M12 3.5c1.5 2 1.8 3 0 4.5-1.8-1.5-1.5-2.5 0-4.5z"/>',
    'lamp': '<path d="M8 3h8l3 9H5z"/><path d="M12 12v4"/><path d="M8.5 21c0-3 1.5-5 3.5-5s3.5 2 3.5 5z"/>',
}


def icon(name, size=26, color='currentColor', sw=1.3):
    return ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" width="%d" height="%d" fill="none" '
            'stroke="%s" stroke-width="%s" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">%s</svg>'
            % (size, size, color, sw, ICONS[name]))
