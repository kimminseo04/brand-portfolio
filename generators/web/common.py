"""Shared helpers for the responsive web build (web/): image copies, page wrapper, notices."""
import os
import re
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, '..', '..'))
WEB = os.path.join(ROOT, 'web')
ASSETS = os.path.join(ROOT, 'assets')

NOTICE_LIQ = '※ 포트폴리오용 가상 브랜드입니다. 과도한 음주는 건강에 해로우며, 임신 중 음주는 태아의 건강을 해칠 수 있습니다.'
NOTICE_MUON = '※ 포트폴리오용 가상 브랜드입니다. 제품 정보는 비슷한 실제 판매 상품을 참고했습니다.'
NOTICE_RANOK = '※ 포트폴리오용 가상 브랜드입니다. 정보는 비슷한 실제 숙소를 참고했습니다.'

_done = set()


def img_file(brand, name, maxw=1600):
    """Copy assets/<brand>/<name>.jpg into web/img/<brand>/ at two widths; return the relative path from a page
    one folder deep (web/<x>/page.html)."""
    key = (brand, name)
    if key not in _done:
        src = os.path.join(ASSETS, brand, name + '.jpg')
        out = os.path.join(WEB, 'img', brand)
        os.makedirs(out, exist_ok=True)
        im = Image.open(src).convert('RGB')
        for w, suf, q in ((maxw, '', 80), (760, '-s', 78)):
            r = im if im.width <= w else im.resize((w, round(im.height * w / im.width)), Image.LANCZOS)
            r.save(os.path.join(out, name + suf + '.jpg'), quality=q, optimize=True, progressive=True)
        _done.add(key)
    return '../img/%s/%s' % (brand, name)


def img(brand, name, alt, cls='', eager=False, sizes='100vw', style=''):
    p = img_file(brand, name)
    return ('<img class="%s" src="%s.jpg" srcset="%s-s.jpg 760w, %s.jpg 1600w" sizes="%s" alt="%s" loading="%s" '
            'decoding="async"%s>') % (cls, p, p, p, sizes, alt, 'eager' if eager else 'lazy',
                                       ' style="%s"' % style if style else '')


BASE_CSS = """
*{box-sizing:border-box;min-width:0}
html{-webkit-text-size-adjust:100%;scroll-behavior:smooth}
body{margin:0;overflow-x:clip;word-break:keep-all;overflow-wrap:break-word;line-break:strict}
h1{text-wrap:balance}
h2,h3,h4,blockquote,p,li,dd,td,th,figcaption{text-wrap:pretty}
.hd nav>a,.seg>*,.tabs>a{flex:none}
img{display:block;max-width:100%}
a{color:inherit}
.g{padding-left:max(5vw,16px,env(safe-area-inset-left,0px));padding-right:max(5vw,16px,env(safe-area-inset-right,0px))}
.in{max-width:clamp(1240px,86.111vw,1680px);margin-inline:auto}
.sr{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0)}
[hidden]{display:none!important}
@media(prefers-reduced-motion:reduce){*{scroll-behavior:auto!important;transition:none!important;animation:none!important}}
"""


def _fluid_attrs(body):
    return re.sub(r'style="([^"]*)"', lambda m: 'style="%s"' % fluid(m.group(1)), body)


# ---- proportional scaling (owner 12-14): layouts are drawn for 1440; from 1440 up to 1920 the
# type, spacing and content width grow with the window. Below 1440 nothing changes (mobile = 390 layout).
_BASE = 1440.0
_PROP = re.compile(r'(?<![-\w])(font-size|gap|row-gap|column-gap|padding(?:-(?:top|right|bottom|left|block|inline))?|margin(?:-(?:top|right|bottom|left|block|inline))?)\s*:\s*([^;}"\']+)')
_PX = re.compile(r'(?<![\w.(*/+-])(\d+(?:\.\d+)?)px')
_CLAMP = re.compile(r'clamp\(([^,()]+),([^,()]+),\s*(\d+(?:\.\d+)?)px\)')


def _grow(prop, n):
    if prop == 'font-size':
        return 1.15 if n <= 18 else 4 / 3
    return 4 / 3


def _fluid_value(prop, val):
    if 'var(' in val or 'calc(' in val:
        return val
    if 'clamp(' in val:
        return _CLAMP.sub(lambda m: 'clamp(%s,%s,clamp(%spx,%gvw,%gpx))' % (m.group(1), m.group(2), m.group(3), round(float(m.group(3)) / _BASE * 100, 3), round(float(m.group(3)) * 4 / 3, 1)), val)

    def one(m):
        n = float(m.group(1))
        if n < 8:
            return m.group(0)
        hi = round(n * _grow(prop, n), 1)
        return 'clamp(%gpx,%gvw,%gpx)' % (n, round(n / _BASE * 100, 3), hi)
    return _PX.sub(one, val)


def fluid(text):
    return _PROP.sub(lambda m: '%s:%s' % (m.group(1), _fluid_value(m.group(1), m.group(2))), text)


def doc(path, title, desc, fonts, css, body, js='', scheme='light', theme='#000', icon=''):
    """Write a full standalone HTML document to web/<path>."""
    html = ('<!doctype html>\n<html lang="ko">\n<head>\n<meta charset="utf-8">\n'
            '<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">\n'
            '<title>%s</title>\n<meta name="description" content="%s">\n<meta name="theme-color" content="%s">\n'
            '<meta name="color-scheme" content="%s">\n'
            '<meta property="og:title" content="%s">\n<meta property="og:description" content="%s">\n%s'
            '<link rel="preconnect" href="https://fonts.googleapis.com">\n<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>\n'
            '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?%s&display=swap">\n'
            '<style>%s%s</style>\n</head>\n<body>\n%s\n%s</body>\n</html>\n') % (
        title, desc, theme, scheme, title, desc,
        ('<link rel="icon" href="%s">\n' % icon) if icon else '', fonts, BASE_CSS, fluid(css), _fluid_attrs(body),
        ('<script>\n{\n%s\n}\n</script>\n' % js) if js else '')
    full = os.path.join(WEB, path)
    os.makedirs(os.path.dirname(full), exist_ok=True)
    with open(full, 'w', encoding='utf-8') as fh:
        fh.write(html)
    return full


def svg_file(path, svg):
    full = os.path.join(WEB, path)
    os.makedirs(os.path.dirname(full), exist_ok=True)
    with open(full, 'w', encoding='utf-8') as fh:
        fh.write(svg)
