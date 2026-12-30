"""Photographic finish shared by all three generators.

No photos are used: these helpers add the cues that make a drawn object read as a photograph —
cylindrical shading, specular highlights, rim light, material grain, contact shadow, film grain, vignette.
"""
import itertools

_n = itertools.count()


def _id():
    return 'ph%d' % next(_n)


# Film grain: tiny tiled fractal-noise SVG, blended over the whole artboard.
_NOISE = ("data:image/svg+xml;utf8,%3Csvg xmlns='http://www.w3.org/2000/svg' width='240' height='240'%3E"
          "%3Cfilter id='n'%3E%3CfeTurbulence type='fractalNoise' baseFrequency='.9' numOctaves='2' stitchTiles='stitch'/%3E"
          "%3CfeColorMatrix values='1 0 0 0 0 1 0 0 0 0 1 0 0 0 0 0 0 0 0 1'/%3E%3C/filter%3E"
          "%3Crect width='100%25' height='100%25' filter='url(%23n)'/%3E%3C/svg%3E")


def grain_css(opacity=.08, vignette=.0):
    css = ('body::after{content:"";position:fixed;inset:0;pointer-events:none;z-index:2147483647;'
           'background-image:url("%s");background-size:240px 240px;mix-blend-mode:overlay;opacity:%s}' % (_NOISE, opacity))
    if vignette:
        css += ('body::before{content:"";position:fixed;inset:0;pointer-events:none;z-index:2147483646;'
                'background:radial-gradient(120%% 90%% at 50%% 45%%,rgba(0,0,0,0) 55%%,rgba(0,0,0,%s) 100%%)}' % vignette)
    return css


def cylinder(sil, x0, x1, y0, y1, material='glass', rim='#ffffff', strength=1.0):
    """Overlay for an upright cylindrical object whose outline is the SVG path `sil` (viewBox units).

    material: glass | metal | ceramic | paper
    """
    i = _id()
    w = x1 - x0
    s = strength
    if material == 'metal':
        stops = [(0, '#000', .55), (.08, '#000', .1), (.2, '#fff', .55), (.26, '#fff', .05), (.5, '#000', .12),
                 (.68, '#fff', .28), (.74, '#fff', 0), (.9, '#000', .35), (1, '#000', .7)]
    elif material == 'ceramic':
        stops = [(0, '#000', .28), (.18, '#000', .06), (.38, '#fff', .1), (.55, '#fff', 0), (.8, '#000', .1), (1, '#000', .38)]
    elif material == 'paper':
        stops = [(0, '#000', .25), (.2, '#000', 0), (.45, '#fff', .08), (.8, '#000', .05), (1, '#000', .3)]
    else:  # glass
        stops = [(0, '#000', .6), (.06, '#000', .22), (.14, '#fff', .0), (.2, '#fff', .3), (.24, '#fff', .02),
                 (.55, '#000', .0), (.82, '#000', .18), (.93, '#000', .5), (1, '#000', .75)]
    grad = ''.join('<stop offset="%s" stop-color="%s" stop-opacity="%.3f"/>' % (o, c, min(1, a * s)) for o, c, a in stops)
    out = ['<defs><clipPath id="%sc"><path d="%s"/></clipPath>'
           '<linearGradient id="%sg" x1="%s" x2="%s" y1="0" y2="0" gradientUnits="userSpaceOnUse">%s</linearGradient>'
           '<linearGradient id="%sv" x1="0" x2="0" y1="%s" y2="%s" gradientUnits="userSpaceOnUse">'
           '<stop offset="0" stop-color="#fff" stop-opacity="%.2f"/><stop offset=".25" stop-color="#fff" stop-opacity="0"/>'
           '<stop offset=".85" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity="%.2f"/></linearGradient>'
           '<filter id="%sb" x="-50%%" y="-5%%" width="200%%" height="110%%"><feGaussianBlur stdDeviation="%s"/></filter>'
           '<filter id="%sn" x="0" y="0" width="100%%" height="100%%"><feTurbulence type="fractalNoise" baseFrequency="%s" numOctaves="3" seed="%d"/>'
           '<feColorMatrix values="0 0 0 0 .5 0 0 0 0 .5 0 0 0 0 .5 0 0 0 %s 0"/><feComposite in2="SourceGraphic" operator="in"/></filter></defs>'
           % (i, sil, i, x0, x1, grad, i, y0, y1, .12 * s, .35 * s, i, w * .02, i,
              {'glass': .6, 'metal': 1.2, 'ceramic': .9, 'paper': 1.1}[material], int(x0 + y0) % 97,
              {'glass': .07, 'metal': .12, 'ceramic': .3, 'paper': .25}[material])]
    g = '<g clip-path="url(#%sc)">' % i
    g += '<rect x="%s" y="%s" width="%s" height="%s" fill="url(#%sg)"/>' % (x0, y0, w, y1 - y0, i)
    g += '<rect x="%s" y="%s" width="%s" height="%s" fill="url(#%sv)"/>' % (x0, y0, w, y1 - y0, i)
    # sharp specular strip + soft wide sheen + right rim light
    if material in ('glass', 'metal', 'ceramic'):
        g += ('<rect x="%s" y="%s" width="%s" height="%s" rx="%s" fill="#fff" opacity="%.2f" filter="url(#%sb)"/>'
              % (x0 + w * .17, y0 + (y1 - y0) * .04, w * .035, (y1 - y0) * .9, w * .02, {'glass': .75, 'metal': .7, 'ceramic': .16}[material] * s, i))
        g += ('<rect x="%s" y="%s" width="%s" height="%s" fill="#fff" opacity="%.2f" filter="url(#%sb)"/>'
              % (x0 + w * .64, y0 + (y1 - y0) * .1, w * .1, (y1 - y0) * .8, .12 * s, i))
        g += ('<rect x="%s" y="%s" width="%s" height="%s" fill="%s" opacity="%.2f" filter="url(#%sb)"/>'
              % (x1 - w * .05, y0, w * .03, y1 - y0, rim, (.25 if material == 'ceramic' else .55) * s, i))
    g += '<rect x="%s" y="%s" width="%s" height="%s" fill="#808080" filter="url(#%sn)" style="mix-blend-mode:overlay"/>' % (x0, y0, w, y1 - y0, i)
    g += '</g>'
    out.append(g)
    return ''.join(out)


def contact_shadow(cx, y, w, dark=True, op=.75):
    """Soft elliptical contact shadow (absolute div), centred at cx on floor line y."""
    col = '0,0,0' if dark else '70,60,50'
    return ('<div style="position:absolute;left:%.1fpx;top:%.1fpx;width:%.1fpx;height:%.1fpx;border-radius:50%%;'
            'background:radial-gradient(closest-side,rgba(%s,%s),rgba(%s,0));pointer-events:none"></div>'
            % (cx - w / 2, y - w * .05, w, w * .1, col, op, col))


# ---------------------------------------------------------------- real photo slots
# GPT supplies photographs into assets/<brand>/<name>.<ext> (names in docs/briefs/photoreal-assets.md).
# When a file exists the artboard uses it; otherwise the drawn scene stays as the fallback.
import os as _os

ROOT = _os.path.normpath(_os.path.join(_os.path.dirname(_os.path.abspath(__file__)), '..', '..'))
EXTS = ('jpg', 'jpeg', 'png', 'webp')


# GPT's first delivery used n00/m00/r00 names for the main-board shots.
ALIASES = {'n01_lineup': ['n00_main_hero'], 'm01_hero_still_life': ['m00_main_still_life'], 'r03_1700_bluehour': ['r00_main_bluehour'], 'm04_supper_detail': ['m04_plate_macro'], 'r09_waves': ['r09_night_waves']}


def find_photo(brand, name):
    """Relative URL usable from canvases/<brand>/ and preview/<brand>/, or None."""
    for nm in [name] + ALIASES.get(name, []):
        for ext in EXTS:
            if _os.path.exists(_os.path.join(ROOT, 'assets', brand, '%s.%s' % (nm, ext))):
                return '../../assets/%s/%s.%s' % (brand, nm, ext)
    return None


FEATHER = 'radial-gradient(closest-side,#000 %s%%,rgba(0,0,0,0) 100%%)'


def _mask(feather):
    """feather: int → soft oval; ('top', px) → fade in from the top; ('rect', px) → fade all four edges."""
    if not feather:
        return ''
    if isinstance(feather, (int, float)):
        m = FEATHER % feather
        return ';-webkit-mask-image:%s;mask-image:%s' % (m, m)
    kind, px = feather
    if kind == 'top':
        m = 'linear-gradient(180deg,rgba(0,0,0,0) 0,#000 %spx)' % px
        return ';-webkit-mask-image:%s;mask-image:%s' % (m, m)
    a = 'linear-gradient(90deg,rgba(0,0,0,0) 0,#000 %spx,#000 calc(100%% - %spx),rgba(0,0,0,0) 100%%)' % (px, px)
    b = 'linear-gradient(180deg,rgba(0,0,0,0) 0,#000 %spx,#000 calc(100%% - %spx),rgba(0,0,0,0) 100%%)' % (px, px)
    return (';-webkit-mask-image:%s,%s;-webkit-mask-composite:source-in;mask-image:%s,%s;mask-composite:intersect'
            % (a, b, a, b))


def photo_img(brand, name, style, label=None, pos='50% 50%', box=None, bg=None, feather=None, flip=False, scrim=None):
    """<img> in place of a scene. With box=(x, y, w, h) the photo sits in that part of the board (soft edges
    when feather is a % like 55), over a plain `bg`, so the board's text keeps clear ground."""
    url = find_photo(brand, name)
    if not url:
        return None
    tf = ';transform:scaleX(-1)' if flip else ''
    if scrim:  # soft wash behind text sitting on the photo: (edge, colour, px)
        edge, col, px = scrim
        ang = {'bottom': '0deg', 'top': '180deg', 'left': '90deg'}[edge]
        img = photo_img(brand, name, style, label, pos, box, bg, feather, flip)
        if not img:
            return None
        return img + ('<div style="position:absolute;left:0;right:0;%s:0;height:%spx;pointer-events:none;'
                      'background:linear-gradient(%s,%s 0%%,rgba(0,0,0,0) 100%%)"></div>' % (edge, px, ang, col)
                      if edge in ('bottom', 'top') else '')
    if not box:
        mk = _mask(feather)
        return ('<img src="%s" alt="%s" style="%s;object-fit:cover;object-position:%s;display:block%s%s">'
                % (url, label or '', style, pos, tf, mk))
    x, y, w, h = box
    mk = _mask(feather)
    return ('<div style="%s;background:%s;overflow:hidden" role="img" aria-label="%s">'
            '<img src="%s" alt="" style="position:absolute;left:%spx;top:%spx;width:%spx;height:%spx;object-fit:cover;object-position:%s;display:block%s%s"></div>'
            % (style, bg or 'transparent', label or '', url, x, y, w, h, pos, tf, mk))


def photo_box(brand, name, w, h, pos='50% 50%', fade=None):
    """Absolute w×h box filled with the photo (cover). `fade` = background colour to blend into at top/bottom."""
    url = find_photo(brand, name)
    if not url:
        return None
    out = ('<div style="position:absolute;left:0;top:0;width:%spx;height:%spx;background:url(%s) %s/cover no-repeat"></div>'
           % (w, h, url, pos))
    if fade:  # feather every edge into the board's background
        out = out.replace('no-repeat"', 'no-repeat;-webkit-mask-image:%s;mask-image:%s"' % (FEATHER % 50, FEATHER % 50))
    return out


def with_photo(sc, brand, name, pos='50% 50%', **kw):
    """Tag a Scene so Scene.svg() renders the photo instead when it exists (kw: box, bg, feather, flip)."""
    sc.photo = (brand, name, pos, kw)
    return sc


# ---- 1920 desktop boards (owner 12-14): landing pages keep their 1440 composition and are shown
# 4/3 larger on a 1920 board. CSS zoom also scales vw/vh, so those are scaled back by 3/4.
DESKTOP_W = 1920
_ZOOM = DESKTOP_W / 1440.0


def _unzoom_viewport_units(text):
    import re
    return re.sub(r'(?<![\w.#-])(\d+(?:\.\d+)?)(vw|vh)\b',
                  lambda m: '%g%s' % (round(float(m.group(1)) / _ZOOM, 3), m.group(2)), text)


def desktop1920(root, css=''):
    """Wrap a 1440-wide landing root for a 1920 board. Returns (root, css)."""
    return ('<div style="zoom:%.7f">%s</div>' % (_ZOOM, _unzoom_viewport_units(root)),
            _unzoom_viewport_units(css))
