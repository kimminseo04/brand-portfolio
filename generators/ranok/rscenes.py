"""SVG seaside scenes for the RANOK canvas (time-of-day variants)."""
import random
import sys

import os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'muon'))
from objects import Scene, uid, _r as r  # noqa: E402

# palette per time of day: 0 sunrise, 1 morning, 2 blue hour, 3 night
PAL = {
    0: dict(sky=['#1B2740', '#59607D', '#C98A82', '#F0B98C'], sea=['#D0907F', '#5C5468', '#1A2631'],
            isle='#3B3548', bld='#0B0F13', slat='#1A2026', glass=('#1A2A33', '#2B3E48'), lit=.55,
            deck=('#16110E', '#0A0807')),
    1: dict(sky=['#8FB0C2', '#C5D6DA', '#E6E7DF', '#F1EFE6'], sea=['#B4CBCC', '#6C95A2', '#2F5565'],
            isle='#7E9AA3', bld='#2D3236', slat='#454B4F', glass=('#33474F', '#4F666F'), lit=0,
            deck=('#2A241E', '#171310')),
    2: dict(sky=['#1E2C45', '#4A5878', '#A98A8E', '#E2A57C'], sea=['#C8987F', '#3B5064', '#0F1A23'],
            isle='#26354A', bld='#080C10', slat='#151B21', glass=('#16242C', '#223540'), lit=.95,
            deck=('#130F0C', '#080605')),
    3: dict(sky=['#03070A', '#0A141B', '#13232D', '#1E3340'], sea=['#27404C', '#0D1920', '#04080B'],
            isle='#0B151C', bld='#05080B', slat='#10161B', glass=('#0F1A20', '#1B2A32'), lit=1,
            deck=('#0E0B09', '#050403')),
}
AMBER = '#E7B070'


def _lin(i, stops):
    s = ''.join('<stop offset="%s" stop-color="%s"/>' % (o, c) for o, c in stops)
    return '<linearGradient id="%s" x1="0" y1="0" x2="0" y2="1">%s</linearGradient>' % (i, s)


def _glow(i, color, op):
    return ('<radialGradient id="%s" cx="50%%" cy="50%%" r="50%%"><stop offset="0" stop-color="%s" stop-opacity="%s"/>'
            '<stop offset="1" stop-color="%s" stop-opacity="0"/></radialGradient>' % (i, color, op, color))


def world(sc, t, hz_ratio=.56, seed=1, sun=None):
    """Sky, sun or moon, distant island and sea. Returns the horizon y."""
    P = PAL[t]
    w, h = sc.w, sc.h
    hz = h * hz_ratio
    rng = random.Random(seed * 10 + t)
    i = uid()
    unit = min(w, h * 1.6)
    defs = _lin(i + 's', list(zip((0, .45, .8, 1), P['sky']))) + _lin(i + 'm', [(0, P['sea'][0]), (.35, P['sea'][1]), (1, P['sea'][2])])
    body = '<rect width="%s" height="%s" fill="url(#%ss)"/>' % (r(w), r(hz + 1), i)
    sun_x = (sun[0] if sun else .64) * w
    sfx, sfy = sun if sun else (.72, .2)
    if t == 3:
        for _ in range(70):
            body += '<circle cx="%s" cy="%s" r="%s" fill="#EDE8DA" opacity="%s"/>' % (
                r(rng.random() * w), r(rng.random() * hz * .8), r(.5 + rng.random() * .9), r(.25 + rng.random() * .6))
    if t == 0:
        defs += _glow(i + 'g', '#FFD9A8', .55)
        R = .045 * unit
        body += '<circle cx="%s" cy="%s" r="%s" fill="url(#%sg)"/>' % (r(sun_x), r(hz - .005 * h), r(R * 7), i)
        body += '<circle cx="%s" cy="%s" r="%s" fill="#FFE6BE"/>' % (r(sun_x), r(hz - .004 * h), r(R))
    elif t == 1:
        defs += _glow(i + 'g', '#FFFFFF', .5)
        R = .03 * unit
        body += '<circle cx="%s" cy="%s" r="%s" fill="url(#%sg)"/>' % (r(sfx * w), r(sfy * h), r(R * 6), i)
        body += '<circle cx="%s" cy="%s" r="%s" fill="#FFFFFF" opacity=".85"/>' % (r(sfx * w), r(sfy * h), r(R))
    elif t == 2:
        defs += _glow(i + 'g', '#F2A97A', .42)
        body += '<ellipse cx="%s" cy="%s" rx="%s" ry="%s" fill="url(#%sg)"/>' % (r(.4 * w), r(hz), r(.55 * w), r(.16 * h), i)
    else:
        defs += _glow(i + 'g', '#EDE6D3', .35)
        R = .028 * unit
        mx, my = sfx * w, sfy * h
        body += '<circle cx="%s" cy="%s" r="%s" fill="url(#%sg)"/>' % (r(mx), r(my), r(R * 7), i)
        body += '<circle cx="%s" cy="%s" r="%s" fill="#EFE8D4"/>' % (r(mx), r(my), r(R))
        body += '<circle cx="%s" cy="%s" r="%s" fill="#B9B29E" opacity=".35"/>' % (r(mx - R * .3), r(my + R * .2), r(R * .3))
        body += '<circle cx="%s" cy="%s" r="%s" fill="#B9B29E" opacity=".28"/>' % (r(mx + R * .35), r(my - R * .3), r(R * .2))
        sun_x = mx
    # distant island
    body += ('<path d="M%s %s Q%s %s %s %s T%s %s L%s %s Z" fill="%s"/>' % (
        r(.56 * w), r(hz + 1), r(.64 * w), r(hz - .03 * h), r(.78 * w), r(hz - .012 * h), r(w + 4), r(hz - .02 * h),
        r(w + 4), r(hz + 1), P['isle']))
    # sea
    body += '<rect y="%s" width="%s" height="%s" fill="url(#%sm)"/>' % (r(hz), r(w), r(h - hz + 1), i)
    # photographic water: stretched ripple noise, stronger near the viewer, plus a soft haze band on the horizon
    body += ('<filter id="%(i)sw" x="0" y="0" width="100%%" height="100%%"><feTurbulence type="fractalNoise" baseFrequency=".0016 .075" numOctaves="3" seed="%(sd)d"/>'
             '<feColorMatrix values="0 0 0 0 1 0 0 0 0 1 0 0 0 0 1 2.4 0 0 0 -1.25"/></filter>'
             '<filter id="%(i)sd" x="0" y="0" width="100%%" height="100%%"><feTurbulence type="fractalNoise" baseFrequency=".003 .16" numOctaves="2" seed="%(sd2)d"/>'
             '<feColorMatrix values="0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 2.2 0 0 0 -1.15"/></filter>'
             '<linearGradient id="%(i)sf" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff" stop-opacity=".25"/><stop offset="1" stop-color="#fff"/></linearGradient>'
             '<mask id="%(i)sk"><rect y="%(hz)s" width="%(w)s" height="%(sh)s" fill="url(#%(i)sf)"/></mask>'
             % dict(i=i, sd=seed * 7 + t, sd2=seed * 11 + t, hz=r(hz), w=r(w), sh=r(h - hz + 1)))
    body += ('<g mask="url(#%(i)sk)"><rect y="%(hz)s" width="%(w)s" height="%(sh)s" filter="url(#%(i)sw)" opacity="%(wo)s"/>'
             '<rect y="%(hz)s" width="%(w)s" height="%(sh)s" filter="url(#%(i)sd)" opacity=".35"/></g>'
             % dict(i=i, hz=r(hz), w=r(w), sh=r(h - hz + 1), wo={0: .22, 1: .3, 2: .2, 3: .14}[t]))
    haze = {0: '#F6C9A0', 1: '#FFFFFF', 2: '#E6B08F', 3: '#2A4452'}[t]
    defs += ('<linearGradient id="%shz" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="%s" stop-opacity="0"/>'
             '<stop offset=".5" stop-color="%s" stop-opacity=".38"/><stop offset="1" stop-color="%s" stop-opacity="0"/></linearGradient>' % (i, haze, haze, haze))
    body += '<rect y="%s" width="%s" height="%s" fill="url(#%shz)"/>' % (r(hz - .05 * h), r(w), r(.09 * h), i)
    # reflected glow
    if t in (0, 3):
        col = '#FFE0B0' if t == 0 else '#EFE8D4'
        for k in range(15):
            y = hz + 4 + k * (h - hz) * .042
            ww = (.03 + k * .018) * unit * (.7 + rng.random() * .6)
            x = sun_x + (rng.random() - .5) * ww * .35
            body += '<rect x="%s" y="%s" width="%s" height="%s" rx="1.5" fill="%s" opacity="%s"/>' % (
                r(x - ww / 2), r(y), r(ww), r(1.6 + k * .12), col, r(max(.08, .55 - k * .035)))
    # wave streaks
    for k in range(46):
        d = rng.random() ** 1.6
        y = hz + 6 + d * (h - hz) * .9
        ww = (14 + rng.random() * 90) * (.35 + d * 1.1) * (unit / 1300 + .4)
        x = rng.random() * w
        op = .05 + rng.random() * .10
        body += '<rect x="%s" y="%s" width="%s" height="1.3" rx=".6" fill="#FFFFFF" opacity="%s"/>' % (r(x), r(y), r(ww), r(op))
    sc.raw(defs, body)
    return hz


def house(sc, t, hz, right=.46, deck=.88, seed=2):
    """Modern low volume with slatted wall and a window band, on a timber deck."""
    P = PAL[t]
    w, h = sc.w, sc.h
    i = uid()
    dk = h * deck
    by0 = hz - .26 * h
    bx1 = right * w
    defs = (
        '<pattern id="%sp" patternUnits="userSpaceOnUse" width="14" height="10"><rect width="5" height="10" fill="%s"/></pattern>' % (i, P['slat']) +
        _lin(i + 'gl', [(0, P['glass'][0]), (1, P['glass'][1])]) +
        _lin(i + 'lt', [(0, '#FFD79A'), (1, '#F0A94F')]) +
        _lin(i + 'dk', [(0, P['deck'][0]), (1, P['deck'][1])]) +
        _glow(i + 'rf', '#F2B25C', .55))
    body = ''
    # wall + roof slab
    body += '<rect x="-6" y="%s" width="%s" height="%s" fill="%s"/>' % (r(by0 + .022 * h), r(bx1 + 6), r(dk - by0 - .022 * h), P['bld'])
    body += '<rect x="-6" y="%s" width="%s" height="%s" fill="%s"/>' % (r(by0 + .022 * h), r(bx1 + 6), r(dk - by0 - .022 * h), 'url(#%sp)' % i)
    body += '<rect x="-10" y="%s" width="%s" height="%s" fill="%s"/>' % (r(by0), r(bx1 + 36), r(.022 * h), P['bld'])
    # window band, three panes
    wx0, wx1 = .05 * w, bx1 - .05 * w
    wy0, wh = by0 + .10 * h, .34 * h
    pw = (wx1 - wx0) / 3.0
    for k in range(3):
        x = wx0 + k * pw
        body += '<rect x="%s" y="%s" width="%s" height="%s" fill="url(#%sgl)"/>' % (r(x + 2), r(wy0), r(pw - 4), r(wh), i)
        if P['lit']:
            lv = P['lit'] * (1.0, .55, .85)[k]
            body += '<rect x="%s" y="%s" width="%s" height="%s" fill="url(#%slt)" opacity="%s"/>' % (r(x + 2), r(wy0), r(pw - 4), r(wh), i, r(.78 * lv))
        # sheer curtain hint / sill
        body += '<rect x="%s" y="%s" width="%s" height="3" fill="#000" opacity=".5"/>' % (r(x + 2), r(wy0 + wh - 3), r(pw - 4))
    if P['lit']:
        body += '<ellipse cx="%s" cy="%s" rx="%s" ry="%s" fill="url(#%srf)" opacity="%s"/>' % (
            r((wx0 + wx1) / 2), r(dk + .02 * h), r((wx1 - wx0) * .7), r(.05 * h), i, r(P['lit'] * .8))
    # concrete grain on the wall, sky reflection sheen on the glass, light bloom from lit panes
    body += ('<filter id="%(i)scn" x="0" y="0" width="100%%" height="100%%"><feTurbulence type="fractalNoise" baseFrequency=".9" numOctaves="3" seed="%(sd)d"/>'
             '<feColorMatrix values="0 0 0 0 .6 0 0 0 0 .6 0 0 0 0 .6 0 0 0 .5 0"/></filter>'
             '<rect x="-6" y="%(y)s" width="%(w)s" height="%(hh)s" filter="url(#%(i)scn)" opacity=".18" style="mix-blend-mode:screen"/>'
             % dict(i=i, sd=seed + t, y=r(by0), w=r(bx1 + 6), hh=r(dk - by0)))
    defs += ('<linearGradient id="%ssh" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#fff" stop-opacity="0"/>'
             '<stop offset=".42" stop-color="#fff" stop-opacity="0"/><stop offset=".5" stop-color="#fff" stop-opacity=".16"/>'
             '<stop offset=".6" stop-color="#fff" stop-opacity="0"/></linearGradient>'
             '<filter id="%sbl" x="-30%%" y="-30%%" width="160%%" height="160%%"><feGaussianBlur stdDeviation="%s"/></filter>' % (i, i, r(.02 * h)))
    for k in range(3):
        x = wx0 + k * pw
        body += '<rect x="%s" y="%s" width="%s" height="%s" fill="url(#%ssh)"/>' % (r(x + 2), r(wy0), r(pw - 4), r(wh), i)
        if P['lit']:
            lv = P['lit'] * (1.0, .55, .85)[k]
            body += '<rect x="%s" y="%s" width="%s" height="%s" fill="#FFC97A" opacity="%s" filter="url(#%sbl)" style="mix-blend-mode:screen"/>' % (
                r(x + 8), r(wy0 + 6), r(pw - 16), r(wh - 12), r(.35 * lv), i)
    # deck
    body += '<rect y="%s" width="%s" height="%s" fill="url(#%sdk)"/>' % (r(dk), r(w), r(h - dk + 1), i)
    for k in range(1, 6):
        body += '<rect y="%s" width="%s" height="1" fill="#fff" opacity=".07"/>' % (r(dk + (h - dk) * (k / 6.0) ** 1.3), r(w))
    body += '<rect y="%s" width="%s" height="1.5" fill="#fff" opacity=".18"/>' % (r(dk - 1), r(w))
    sc.raw(defs, body)


def vignette(sc, a=.5):
    i = uid()
    sc.raw('<radialGradient id="%sv" cx="50%%" cy="48%%" r="75%%"><stop offset=".55" stop-color="#000" stop-opacity="0"/>'
           '<stop offset="1" stop-color="#000" stop-opacity="%s"/></radialGradient>' % (i, a),
           '<rect width="%s" height="%s" fill="url(#%sv)"/>' % (r(sc.w), r(sc.h), i))


def sea_scene(w, h, t, hz=.56, right=.46, seed=1, vig=.5, sun=None):
    sc = Scene(w, h)
    z = world(sc, t, hz, seed, sun)
    house(sc, t, z, right=right, seed=seed)
    vignette(sc, vig)
    return sc


def horizon_scene(w, h, t, hz=.5, seed=1, vig=.5, sun=None):
    sc = Scene(w, h)
    world(sc, t, hz, seed, sun)
    vignette(sc, vig)
    return sc


# --------------------------------------------------------------- room scenes

def _clip(sc, inner, x, y, w, h):
    i = uid()
    sc.raw(''.join(inner.defs) + '<clipPath id="%sc"><rect x="%s" y="%s" width="%s" height="%s"/></clipPath>' % (i, r(x), r(y), r(w), r(h)),
           '<g clip-path="url(#%sc)">%s</g>' % (i, ''.join(inner.parts)))


def room_scene(w, h, t, variant, seed=3, vig=.5):
    """variant 0: bedroom looking at the sea, 1: terrace with chairs, 2: stand-alone house."""
    P = PAL[t]
    sc = Scene(w, h)
    i = uid()
    if variant == 0:
        sc.raw('', '<rect width="%s" height="%s" fill="#0B0908"/>' % (r(w), r(h)))
        wx, wy, ww, wh = .12 * w, .09 * h, .76 * w, .56 * h
        inner = Scene(w, h)
        world(inner, t, .5, seed)
        _clip(sc, inner, wx, wy, ww, wh)
        sc.raw('', ''.join('<rect x="%s" y="%s" width="10" height="%s" fill="#0B0908"/>' % (r(wx + ww * f - 5), r(wy), r(wh)) for f in (.33, .66)))
        sc.raw('', '<rect x="%s" y="%s" width="%s" height="%s" fill="none" stroke="#0B0908" stroke-width="12"/>' % (r(wx), r(wy), r(ww), r(wh)))
        defs = (_lin(i + 'f', [(0, '#1B1511'), (1, '#090706')]) + _lin(i + 'l', [(0, '#E2DACA'), (1, '#9F9685')]) +
                _glow(i + 'a', '#F2B25C', .6))
        dim = {0: .92, 1: .95, 2: .85, 3: .55}[t]
        body = '<rect y="%s" width="%s" height="%s" fill="url(#%sf)"/>' % (r(.65 * h), r(w), r(.35 * h + 1), i)
        body += '<rect x="%s" y="%s" width="%s" height="%s" rx="4" fill="#17120F"/>' % (r(.3 * w), r(.66 * h), r(.4 * w), r(.13 * h))
        body += '<rect x="%s" y="%s" width="%s" height="%s" rx="8" fill="url(#%sl)" opacity="%s"/>' % (r(.32 * w), r(.56 * h), r(.36 * w), r(.12 * h), i, dim)
        body += '<rect x="%s" y="%s" width="%s" height="%s" rx="7" fill="#EDE6D6" opacity="%s"/>' % (r(.34 * w), r(.53 * h), r(.12 * w), r(.06 * h), r(dim * .9))
        body += '<rect x="%s" y="%s" width="%s" height="%s" rx="7" fill="#EDE6D6" opacity="%s"/>' % (r(.54 * w), r(.53 * h), r(.12 * w), r(.06 * h), r(dim * .9))
        body += '<rect x="%s" y="%s" width="%s" height="%s" fill="#000" opacity=".28"/>' % (r(.32 * w), r(.62 * h), r(.36 * w), r(.06 * h))
        body += '<circle cx="%s" cy="%s" r="%s" fill="url(#%sa)"/>' % (r(.18 * w), r(.6 * h), r(.2 * h), i)
        body += '<rect x="%s" y="%s" width="%s" height="%s" rx="2" fill="#F6D9A0"/>' % (r(.176 * w), r(.575 * h), r(.008 * w), r(.05 * h))
        sc.raw(defs, body)
    elif variant == 1:
        z = world(sc, t, .54, seed)
        defs = _lin(i + 'd', [(0, P['deck'][0]), (1, P['deck'][1])])
        dk = .74 * h
        body = '<rect y="%s" width="%s" height="%s" fill="url(#%sd)"/>' % (r(dk), r(w), r(h - dk + 1), i)
        for k in range(1, 7):
            body += '<rect y="%s" width="%s" height="1" fill="#fff" opacity=".07"/>' % (r(dk + (h - dk) * (k / 7.0) ** 1.3), r(w))
        body += '<rect y="%s" width="%s" height="1.5" fill="#fff" opacity=".2"/>' % (r(dk - 1), r(w))
        # glass rail posts
        body += '<rect y="%s" width="%s" height="2" fill="#fff" opacity=".10"/>' % (r(dk - .09 * h), r(w))
        # two lounge chairs and a small table
        for cx in (.36 * w, .64 * w):
            body += ('<path d="M%s %s L%s %s L%s %s L%s %s L%s %s Z" fill="#050709"/>' % (
                r(cx - .06 * w), r(dk + .08 * h), r(cx - .05 * w), r(dk - .03 * h), r(cx + .01 * w), r(dk - .03 * h),
                r(cx + .06 * w), r(dk + .04 * h), r(cx + .06 * w), r(dk + .09 * h)))
        body += '<ellipse cx="%s" cy="%s" rx="%s" ry="%s" fill="#050709"/>' % (r(.5 * w), r(dk + .06 * h), r(.03 * w), r(.012 * h))
        body += '<rect x="%s" y="%s" width="%s" height="%s" fill="#050709"/>' % (r(.499 * w), r(dk + .06 * h), r(.002 * w), r(.05 * h))
        if P['lit']:
            body += '<ellipse cx="%s" cy="%s" rx="%s" ry="%s" fill="#F2B25C" opacity="%s"/>' % (r(.5 * w), r(dk + .05 * h), r(.015 * w), r(.006 * h), r(.8 * P['lit']))
        sc.raw(defs, body)
    else:
        z = world(sc, t, .52, seed)
        defs = (_lin(i + 'd', [(0, '#171310'), (1, '#070504')]) + _lin(i + 'lt', [(0, '#FFD79A'), (1, '#F0A94F')]) +
                '<pattern id="%sp" patternUnits="userSpaceOnUse" width="12" height="10"><rect width="4" height="10" fill="#2A2018"/></pattern>' % i +
                _glow(i + 'rf', '#F2B25C', .5))
        gy = .8 * h
        body = '<rect y="%s" width="%s" height="%s" fill="url(#%sd)"/>' % (r(gy), r(w), r(h - gy + 1), i)
        hx0, hx1, hy0 = .24 * w, .62 * w, .36 * h
        body += '<rect x="%s" y="%s" width="%s" height="%s" fill="#0C0907"/>' % (r(hx0), r(hy0), r(hx1 - hx0), r(gy - hy0))
        body += '<rect x="%s" y="%s" width="%s" height="%s" fill="url(#%sp)"/>' % (r(hx0), r(hy0), r(hx1 - hx0), r(gy - hy0), i)
        body += '<rect x="%s" y="%s" width="%s" height="%s" fill="#0C0907"/>' % (r(hx0 - .02 * w), r(hy0 - .02 * h), r(hx1 - hx0 + .04 * w), r(.024 * h))
        gx0, gw = hx0 + .04 * w, (hx1 - hx0) * .62
        body += '<rect x="%s" y="%s" width="%s" height="%s" fill="%s"/>' % (r(gx0), r(hy0 + .08 * h), r(gw), r((gy - hy0) * .62), P['glass'][1])
        if P['lit']:
            body += '<rect x="%s" y="%s" width="%s" height="%s" fill="url(#%slt)" opacity="%s"/>' % (r(gx0), r(hy0 + .08 * h), r(gw), r((gy - hy0) * .62), i, r(.85 * P['lit']))
            body += '<ellipse cx="%s" cy="%s" rx="%s" ry="%s" fill="url(#%srf)" opacity="%s"/>' % (r(gx0 + gw / 2), r(gy + .02 * h), r(gw * .9), r(.045 * h), i, r(P['lit']))
        body += '<rect x="%s" y="%s" width="%s" height="3" fill="#000" opacity=".5"/>' % (r(gx0), r(hy0 + .08 * h + (gy - hy0) * .62 - 3), r(gw))
        for k in range(5):
            body += '<ellipse cx="%s" cy="%s" rx="%s" ry="%s" fill="#3A3835" opacity="%s"/>' % (
                r(gx0 + gw * .5 + (k % 2) * .02 * w - .01 * w), r(gy + .03 * h + k * .035 * h), r(.03 * w + k * .004 * w), r(.009 * h + k * .002 * h), r(.8 - k * .08))
        for tx, th in ((.74 * w, .34 * h), (.84 * w, .46 * h), (.93 * w, .3 * h)):
            body += '<path d="M%s %s L%s %s L%s %s Z" fill="#06090B"/>' % (r(tx), r(gy - th), r(tx - .04 * w), r(gy), r(tx + .04 * w), r(gy))
        sc.raw(defs, body)
    vignette(sc, vig)
    return sc


# --------------------------------------------------------------- icons

I2 = {
    'building': '<rect x="5" y="3" width="14" height="18"/><path d="M9 7h2M13 7h2M9 11h2M13 11h2M10 21v-4h4v4"/>',
    'person': '<circle cx="12" cy="8" r="3.5"/><path d="M5 20c0-4 3-6 7-6s7 2 7 6"/>',
    'clock': '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>',
    'dining': '<path d="M6 3v7a2 2 0 0 0 2 2v9M10 3v7M8 3v6"/><path d="M17 3c-2 1.5-2.5 5-2.5 8h2.5v10"/>',
    'paw': '<circle cx="7" cy="10" r="1.6"/><circle cx="12" cy="7" r="1.6"/><circle cx="17" cy="10" r="1.6"/><path d="M12 12c-3 0-5 3-5 5 0 2 2 2.5 5 2.5s5-.5 5-2.5c0-2-2-5-5-5z"/>',
    'car': '<path d="M4 15l1.5-5a2 2 0 0 1 2-1.5h9a2 2 0 0 1 2 1.5L20 15v4h-2v-2H6v2H4z"/><circle cx="8" cy="13.5" r=".6"/><circle cx="16" cy="13.5" r=".6"/>',
    'wave': '<path d="M3 9c2-2 4-2 6 0s4 2 6 0 4-2 6 0M3 14c2-2 4-2 6 0s4 2 6 0 4-2 6 0M3 19c2-2 4-2 6 0s4 2 6 0 4-2 6 0"/>',
    'left': '<path d="M15 4l-8 8 8 8"/>',
    'right': '<path d="M9 4l8 8-8 8"/>',
}


def ic(name, size=24, color='currentColor', sw=1.2):
    return ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" width="%d" height="%d" fill="none" stroke="%s" '
            'stroke-width="%s" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">%s</svg>' % (size, size, color, sw, I2[name]))


def local_map(w=1312, h=720):
    """Hand-drawn style coastal map, cream line work on deep teal."""
    sc = Scene(w, h)
    C = '#E6DFCF'
    i = uid()
    sc.raw(_lin(i + 'b', [(0, '#16323A'), (1, '#10262C')]) +
           '<linearGradient id="%sl" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#1D4048"/><stop offset="1" stop-color="#1A3B3B"/></linearGradient>' % i,
           '<rect width="%s" height="%s" fill="url(#%sb)"/>' % (w, h, i) +
           '<path d="M%s 0 C%s %s %s %s %s %s S%s %s %s %s L%s %s L%s 0 Z" fill="url(#%sl)" stroke="%s" stroke-width="1.6"/>' % (
               r(.46 * w), r(.40 * w), r(.2 * h), r(.56 * w), r(.36 * h), r(.5 * w), r(.56 * h), r(.38 * w), r(.8 * h), r(.44 * w), h, w, h, w, i, C))
    rng = random.Random(9)
    for _ in range(46):
        x = rng.random() * .38 * w
        y = 30 + rng.random() * (h - 60)
        ww = 22 + rng.random() * 30
        sc.raw('', '<path d="M%s %s q%s -5 %s 0 t%s 0" fill="none" stroke="%s" stroke-width="1.3" opacity=".45"/>' % (
            r(x), r(y), r(ww / 4), r(ww / 2), r(ww / 2), C))
    # dotted route
    pts = [(.62, .52), (.74, .30), (.86, .50), (.80, .74), (.54, .78), (.52, .28)]
    d = 'M%s %s' % (r(pts[0][0] * w), r(pts[0][1] * h))
    for (x1, y1), (x2, y2) in zip(pts, pts[1:]):
        d += ' Q%s %s %s %s' % (r((x1 + x2) / 2 * w + 30), r((y1 + y2) / 2 * h - 24), r(x2 * w), r(y2 * h))
    sc.raw('', '<path d="%s" fill="none" stroke="%s" stroke-width="1.6" stroke-dasharray="2 7" stroke-linecap="round" opacity=".8"/>' % (d, C))
    labels = [('라녹', pts[0], 'house'), ('등대', pts[1], 'light'), ('해안 산책로', pts[2], 'path'),
              ('선착장', pts[3], 'boat'), ('솔숲', pts[4], 'tree'), ('일출 전망대', pts[5], 'sun')]
    for name, (px, py), kind in labels:
        cx, cy = px * w, py * h
        g = ''
        if kind == 'house':
            g = '<path d="M-22 10 L-22 -6 L0 -20 L22 -6 L22 10 Z"/><path d="M-6 10 V-2 H6 V10"/>'
        elif kind == 'light':
            g = '<path d="M-8 14 L-5 -10 H5 L8 14 Z"/><path d="M-6 -10 L0 -20 L6 -10"/><path d="M-5 0 H5M-6 7 H6M-22 -14 H-12M12 -14 H22"/>'
        elif kind == 'path':
            g = '<path d="M-22 12 C-10 -14 10 14 22 -12"/><path d="M-22 18 C-10 -8 10 20 22 -6"/>'
        elif kind == 'boat':
            g = '<path d="M-22 4 H22 L14 14 H-14 Z"/><path d="M0 4 V-18 L14 -2 H0"/>'
        elif kind == 'tree':
            g = '<path d="M0 -22 L-12 -4 H-5 L-15 10 H15 L5 -4 H12 Z"/><path d="M0 10 V18"/>'
        else:
            g = '<path d="M-22 12 H22"/><path d="M-14 12 A14 14 0 0 1 14 12"/><path d="M0 -10 V-18M-16 -4 L-22 -10M16 -4 L22 -10"/>'
        sc.raw('', '<circle cx="%s" cy="%s" r="46" fill="#16323A" stroke="%s" stroke-width="1.2" opacity=".96"/>'
                   '<g transform="translate(%s %s)" fill="none" stroke="%s" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round">%s</g>'
                   '<text x="%s" y="%s" text-anchor="middle" font-family="Noto Serif KR, serif" font-size="17" fill="%s" stroke="#1C3D42" stroke-width="7" stroke-linejoin="round" paint-order="stroke">%s</text>' % (
                       r(cx), r(cy), C, r(cx), r(cy - 2), C, g, r(cx), r(cy + 72), C, name))
    sc.raw('', '<g transform="translate(%s %s)" fill="none" stroke="%s" stroke-width="1.3"><circle r="22"/><path d="M0 -16 L5 4 L0 0 L-5 4 Z"/>'
               '<text y="-30" text-anchor="middle" font-family="Marcellus, serif" font-size="14" fill="%s" stroke="none">N</text></g>' % (r(w - 70), r(70), C, C))
    return sc
