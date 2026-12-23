"""NOCTURNE & CO. — 'Liner Notes' redesign (Claude draft).

Concept: every mood has its own song, so the line-up is an album.
  SIDE A (bold moods)  : A1 RED NOEL GIN · A2 MIDNIGHT FIZZ · A3 FELIZ NOCHE
  SIDE B (quiet moods) : B1 SNOW RIOT · B2 GLOW WINE · B3 STACVORE
Motifs: vinyl record with the brand colour as its label, five-line staff hairlines,
track numbers, a tempo marking per brand (proposal — owner to confirm).

    python3 generators/nocturne/build.py   -> rewrites canvases/nocturne/*.dc.html
"""
import math
import os
import sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'common'))
from photo import cylinder, grain_css, contact_shadow  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, '..', '..', 'canvases', 'nocturne')

BLACK, IVORY, BRASS = '#0B0B0C', '#EDE6DA', '#B08D57'
MUTE_D, MUTE_L = '#8C857A', '#6E675D'
PLAY = "font-family: 'Playfair Display', serif"
KSANS = "font-family: 'Noto Sans KR', sans-serif"
KSERIF = "font-family: 'Noto Serif KR', serif"

FONTS = ('<link href="https://fonts.googleapis.com/css2?family=Playfair+Display:ital,wght@0,400;0,500;1,400'
         '&amp;family=Anton&amp;family=Bebas+Neue&amp;family=Abril+Fatface&amp;family=Archivo+Black'
         '&amp;family=Cinzel:wght@400;500;600&amp;family=Kaushan+Script&amp;family=Cormorant+Garamond:ital,wght@0,400;1,400'
         '&amp;family=Noto+Serif+KR:wght@300;400&amp;family=Noto+Sans+KR:wght@300;400;500;700&amp;display=swap" rel="stylesheet">')

# Tempo markings are new copy: proposals for the owner, not confirmed.
BRANDS = [
    dict(key='gin', track='A1', name='RED NOEL GIN', html='<span style="color:#FF1F3D">RED</span><br>NOEL<br>GIN',
         font="font-family: 'Cinzel', serif; font-weight: 600", upper=True, kind='gin', type='CRAFT RED GIN', type_ko='레드 크래프트 진',
         bg='#0A0A0A', fg='#F4F4F4', sub='#9A9EA4', accent='#FF1F3D', label='#FF1F3D', label_fg='#0A0A0A',
         copy='Not every gin plays it safe.', ko='모든 진이 무난할 필요는 없죠.',
         mark='Allegro con fuoco', mark_ko='빠르게, 불꽃처럼', notes=['CRANBERRY', 'HIBISCUS', 'PINK PEPPER'], notes_ko='크랜베리 · 히비스커스 · 핑크페퍼',
         size=168, lh=0.88),
    dict(key='fizz', track='A2', name='MIDNIGHT FIZZ', html='MID<span style="color:#E0123F">N</span>IGHT<br>FIZZ',
         font="font-family: 'Bebas Neue', sans-serif", upper=True, kind='can', type='WHISKY HIGHBALL · BLACK CHERRY',
         type_ko='위스키 하이볼 캔', bg='#0B0A10', fg='#F2EEE6', sub='#9C97A6', accent='#E3C27A',
         label='#E0123F', label_fg='#F2EEE6', can=('#17151C', '#2C2933', '#E0123F', '#E3C27A'),
         copy='Crack it open. The night just started.', ko='캔을 따세요. 밤은 이제 시작이에요.',
         mark='Vivace', mark_ko='생기 있게, 빠르게', notes=['12:00 AM', 'FIZZ FIRST. PLANS LATER.'], notes_ko='자정 12시 · 탄산 먼저, 계획은 나중에.',
         size=190, lh=0.86),
    dict(key='feliz', track='A3', name='FELIZ NOCHE', html='Feliz<br><span style="color:#E1062C">Noche</span>',
         font="font-family: 'Kaushan Script', cursive", upper=False, kind='tequila', type='HIBISCUS TEQUILA · BLANCO',
         type_ko='히비스커스 데킬라', bg='#FF3E8A', fg='#14070C', sub='#5A1630', accent='#E1062C',
         label='#E1062C', label_fg='#FFE3EE',
         copy="Made for nights that don't end early.", ko='일찍 끝나지 않는 밤을 위해.',
         mark='Presto festoso', mark_ko='아주 빠르게, 축제처럼', notes=['SIP SLOW. PARTY FAST.'], notes_ko='천천히 마시고, 신나게 놀아요.',
         size=150, lh=0.92, disc='#14070C'),
    dict(key='snow', track='B1', name='SNOW RIOT', html='SNOW<br>RIOT',
         font="font-family: 'Noto Serif KR', serif; font-weight: 300; letter-spacing: 0.24em", upper=True,
         kind='makgeolli', type='SPARKLING MAKGEOLLI', type_ko='스파클링 막걸리', bg='#F7F5F0',
         fg='#1A1A1A', sub='#77736B', accent='#C8102E', label='#F7F5F0', label_fg='#C8102E',
         copy='Pure white. Then, a whisper.', ko='완전한 하양. 그리고, 속삭임.',
         mark='Pianissimo', mark_ko='아주 여리게', notes=['RICE', 'QUIET FIZZ'], notes_ko='쌀 · 조용한 탄산', size=118, lh=1.15),
    dict(key='glow', track='B2', name='GLOW WINE', html='GLOW<br><span style="color:#E8743B">WINE</span>',
         font="font-family: 'Archivo Black', sans-serif", upper=True, kind='can', type='SPICED WINE · SERVE WARM OR COLD',
         type_ko='뱅쇼', bg='#2A0710', fg='#F6E7DA', sub='#B58C7E', accent='#E8743B',
         label='#E8743B', label_fg='#2A0710', can=('#5A0F1F', '#8A1C33', '#E8743B', '#F6E7DA'),
         copy='Hot wine for cold cities.', ko='차가운 도시를 위한 따뜻한 와인.',
         mark='Con calore', mark_ko='따뜻하게', notes=['ORANGE', 'CINNAMON', 'CLOVE'], notes_ko='오렌지 · 시나몬 · 정향', size=132, lh=0.95),
    dict(key='stac', track='B3', name='STACVORE', html='STACVORE',
         font="font-family: 'Cinzel', serif; letter-spacing: 0.08em", upper=True, kind='whisky',
         type='ISLAY STYLE SINGLE MALT · HEAVILY PEATED', type_ko='피티드 싱글몰트', bg='#0D0B0A',
         fg='#EDE3D2', sub='#9C8E7A', accent='#B08D57', label='#8C4A1C', label_fg='#EDE3D2',
         copy='Pick a night. Any night.', copy2='Warm, slow, and deeply smoky.',
         ko='아무 밤이나 골라 보세요. 따뜻하고, 느리고, 깊게 스모키하게.',
         mark='Lento e profondo', mark_ko='느리게, 그리고 깊게', notes=['PEAT', 'SEA SALT', 'DARK CHOCOLATE'], notes_ko='피트 · 바다 소금 · 다크 초콜릿',
         size=104, lh=1.0),
]
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'common'))
from facts import LIQUOR  # noqa: E402  (specs from comparable real products, owner 2026-12-10)
for _b in BRANDS:
    _b['abv'] = LIQUOR[_b['key']]['abv']
B = {b['key']: b for b in BRANDS}
SIDE_A = [B['gin'], B['fizz'], B['feliz']]
SIDE_B = [B['snow'], B['glow'], B['stac']]

NOTICE = ('※ 포트폴리오용 가상 브랜드입니다. 과도한 음주는 건강에 해로우며, '
          '임신 중 음주는 태아의 건강을 해칠 수 있습니다.')

_n = [0]


def uid():
    _n[0] += 1
    return 'n%d' % _n[0]


def f(x):
    return ('%.1f' % x).rstrip('0').rstrip('.')


# ---------------------------------------------------------------- vinyl record
def disc(size, label=None, label_fg=IVORY, text='', sub='', base='#111113', wedges=None, spin=0):
    """A vinyl record as an inline SVG of width/height `size`."""
    i = uid()
    r = size / 2
    c = r
    out = ['<svg width="%s" height="%s" viewBox="0 0 %s %s" xmlns="http://www.w3.org/2000/svg" style="display:block">'
           % (f(size), f(size), f(size), f(size))]
    out.append('<defs><radialGradient id="%sg" cx=".5" cy=".5" r=".5"><stop offset=".3" stop-color="%s"/>'
               '<stop offset=".96" stop-color="%s"/><stop offset="1" stop-color="#000"/></radialGradient>'
               '<linearGradient id="%ss" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#fff" stop-opacity="0"/>'
               '<stop offset=".5" stop-color="#fff" stop-opacity=".16"/><stop offset="1" stop-color="#fff" stop-opacity="0"/>'
               '</linearGradient></defs>' % (i, base, base, i))
    out.append('<circle cx="%s" cy="%s" r="%s" fill="url(#%sg)"/>' % (f(c), f(c), f(r), i))
    lr = r * 0.34
    k = r * 0.97
    step = max(1.6, r / 90)
    while k > lr + 6:
        op = 0.05 if int(k / step) % 3 else 0.09
        out.append('<circle cx="%s" cy="%s" r="%s" fill="none" stroke="#fff" stroke-opacity="%s" stroke-width=".6"/>'
                   % (f(c), f(c), f(k), op))
        k -= step
    # two quiet bands between "tracks"
    for t in (0.62, 0.8):
        out.append('<circle cx="%s" cy="%s" r="%s" fill="none" stroke="#000" stroke-opacity=".55" stroke-width="%s"/>'
                   % (f(c), f(c), f(r * t), f(max(1.5, r / 110))))
    # sheen
    for a in (spin + 35, spin + 215):
        a1, a2 = math.radians(a - 16), math.radians(a + 16)
        out.append('<path d="M%s %s L%s %s A%s %s 0 0 1 %s %s Z" fill="url(#%ss)"/>' % (
            f(c), f(c), f(c + r * .98 * math.cos(a1)), f(c + r * .98 * math.sin(a1)), f(r * .98), f(r * .98),
            f(c + r * .98 * math.cos(a2)), f(c + r * .98 * math.sin(a2)), i))
    # label
    if wedges:
        n = len(wedges)
        for j, col in enumerate(wedges):
            a1 = math.radians(-90 + 360 * j / n)
            a2 = math.radians(-90 + 360 * (j + 1) / n)
            out.append('<path d="M%s %s L%s %s A%s %s 0 0 1 %s %s Z" fill="%s"/>' % (
                f(c), f(c), f(c + lr * math.cos(a1)), f(c + lr * math.sin(a1)), f(lr), f(lr),
                f(c + lr * math.cos(a2)), f(c + lr * math.sin(a2)), col))
        out.append('<circle cx="%s" cy="%s" r="%s" fill="%s"/>' % (f(c), f(c), f(lr * .46), BLACK))
        out.append('<circle cx="%s" cy="%s" r="%s" fill="none" stroke="%s" stroke-width="1"/>' % (f(c), f(c), f(lr * .46), BRASS))
    else:
        out.append('<circle cx="%s" cy="%s" r="%s" fill="%s"/>' % (f(c), f(c), f(lr), label or BRASS))
        out.append('<circle cx="%s" cy="%s" r="%s" fill="none" stroke="%s" stroke-opacity=".35" stroke-width="1"/>'
                   % (f(c), f(c), f(lr * .86), label_fg))
        if text:
            fs = lr * .2
            out.append('<text x="%s" y="%s" text-anchor="middle" fill="%s" font-family="Playfair Display, serif" '
                       'font-size="%s" letter-spacing="%s">%s</text>' % (f(c), f(c - lr * .38), label_fg, f(fs), f(fs * .12), text))
        if sub:
            fs = lr * .085
            out.append('<text x="%s" y="%s" text-anchor="middle" fill="%s" font-family="Noto Sans KR, sans-serif" '
                       'font-size="%s" letter-spacing="%s">%s</text>' % (f(c), f(c + lr * .52), label_fg, f(fs), f(fs * .3), sub))
    out.append('<circle cx="%s" cy="%s" r="%s" fill="%s"/>' % (f(c), f(c), f(max(3, r * .022)), '#d8d2c6'))
    out.append('</svg>')
    return ''.join(out)


# ---------------------------------------------------------------- bottles
SIL = {
    'gin': ('M88 62 H142 V120 C142 140 210 150 214 186 V474 Q214 498 190 498 H40 Q16 498 16 474 V186 C20 150 88 140 88 120 Z', (16, 214, 62, 498), 'glass',
            ('M80 8 Q80 0 88 0 H142 Q150 0 150 8 V62 H80 Z', (80, 150, 0, 62), 'metal')),
    'can': ('M14 34 Q14 28 22 28 H178 Q186 28 186 34 V372 Q186 392 166 392 H34 Q14 392 14 372 Z', (14, 186, 28, 392), 'metal',
            ('M22 22 Q22 8 40 8 H160 Q178 8 178 22 V30 H22 Z', (22, 178, 8, 30), 'metal')),
    'makgeolli': ('M74 44 H126 V70 C126 96 190 110 190 170 V446 Q190 476 160 476 H40 Q10 476 10 446 V170 C10 110 74 96 74 70 Z', (10, 190, 44, 476), 'ceramic',
                  ('M70 6 Q70 0 76 0 H124 Q130 0 130 6 V44 H70 Z', (70, 130, 0, 44), 'ceramic')),
    'tequila': ('M104 58 H146 V92 C146 104 236 116 236 190 V350 Q236 394 192 394 H58 Q14 394 14 350 V190 C14 116 104 104 104 92 Z', (14, 236, 58, 394), 'glass',
                ('M100 0 H150 V58 H100 Z', (100, 150, 0, 58), 'ceramic')),
    'whisky': ('M76 62 H124 V108 C124 128 192 132 192 170 V482 Q192 496 178 496 H22 Q8 496 8 482 V170 C8 132 76 128 76 108 Z', (8, 192, 62, 496), 'glass',
               ('M70 4 Q70 0 74 0 H126 Q130 0 130 4 V58 H70 Z', (70, 130, 0, 58), 'metal')),
}


def bottle(b, h):
    """Product drawn as inline SVG, `h` px tall."""
    i = uid()
    kind = b['kind']
    if kind == 'gin':
        w = h * .46
        vb = (230, 500)
        body = ('<defs><linearGradient id="{i}l" x1="0" x2="0" y1="0" y2="1"><stop offset="0" stop-color="#FF2E4A"/>'
                '<stop offset="1" stop-color="#A3001B"/></linearGradient>'
                '<linearGradient id="{i}c" x1="0" x2="1"><stop offset="0" stop-color="#7d828a"/><stop offset=".45" stop-color="#f2f4f7"/>'
                '<stop offset=".7" stop-color="#9ea3aa"/><stop offset="1" stop-color="#55595f"/></linearGradient></defs>'
                '<rect x="80" y="0" width="70" height="62" rx="8" fill="url(#{i}c)"/>'
                '<path d="M88 62 H142 V120 C142 140 210 150 214 186 V474 Q214 498 190 498 H40 Q16 498 16 474 V186 C20 150 88 140 88 120 Z" '
                'fill="rgba(255,255,255,.06)" stroke="rgba(255,255,255,.35)" stroke-width="2"/>'
                '<path d="M18 228 H212 V472 Q212 496 190 496 H40 Q18 496 18 472 Z" fill="url(#{i}l)"/>'
                '<rect x="48" y="300" width="134" height="120" fill="#0A0A0A"/>'
                '<text x="115" y="350" text-anchor="middle" font-family="Anton, sans-serif" font-size="34" fill="#FF1F3D">RED</text>'
                '<text x="115" y="388" text-anchor="middle" font-family="Anton, sans-serif" font-size="30" fill="#F4F4F4">NOEL GIN</text>'
                '<text x="115" y="408" text-anchor="middle" font-family="Noto Sans KR, sans-serif" font-size="8" letter-spacing="2" fill="#D9DDE3">NOCTURNE &amp; CO.</text>'
                '<rect x="34" y="190" width="14" height="290" fill="#fff" opacity=".16"/>')
    elif kind == 'can':
        c0, c1, c2, c3 = b['can']
        w = h * .5
        vb = (200, 400)
        name = b['name'].split(' ')
        fnt = 'Bebas Neue, sans-serif' if b['key'] == 'fizz' else 'Archivo Black, sans-serif'
        fs = 58 if b['key'] == 'fizz' else 40
        body = ('<defs><linearGradient id="{i}b" x1="0" x2="1"><stop offset="0" stop-color="%s"/><stop offset=".35" stop-color="%s"/>'
                '<stop offset=".6" stop-color="%s"/><stop offset="1" stop-color="%s"/></linearGradient>'
                '<linearGradient id="{i}t" x1="0" x2="1"><stop offset="0" stop-color="#6b6f75"/><stop offset=".5" stop-color="#e6e8eb"/>'
                '<stop offset="1" stop-color="#6b6f75"/></linearGradient></defs>'
                '<path d="M22 22 Q22 8 40 8 H160 Q178 8 178 22 V30 H22 Z" fill="url(#{i}t)"/>'
                '<path d="M14 34 Q14 28 22 28 H178 Q186 28 186 34 V372 Q186 392 166 392 H34 Q14 392 14 372 Z" fill="url(#{i}b)"/>'
                '<rect x="14" y="300" width="172" height="6" fill="%s"/>'
                '<text x="100" y="%s" text-anchor="middle" font-family="%s" font-size="%s" fill="%s">%s</text>'
                '<text x="100" y="%s" text-anchor="middle" font-family="%s" font-size="%s" fill="%s">%s</text>'
                '<text x="100" y="336" text-anchor="middle" font-family="Noto Sans KR, sans-serif" font-size="8" letter-spacing="2" fill="%s">NOCTURNE &amp; CO.</text>'
                '<rect x="32" y="34" width="12" height="356" fill="#fff" opacity=".12"/>'
                % (c0, c1, c1, c0, c2, 150 if b['key'] == 'fizz' else 156, fnt, fs, c3, name[0],
                   150 + fs * .95 if b['key'] == 'fizz' else 156 + fs, fnt, fs, c2, name[1], c3))
    elif kind == 'makgeolli':
        w = h * .42
        vb = (200, 480)
        body = ('<defs><linearGradient id="{i}w" x1="0" x2="1"><stop offset="0" stop-color="#e9e6df"/><stop offset=".4" stop-color="#ffffff"/>'
                '<stop offset="1" stop-color="#dcd8cf"/></linearGradient></defs>'
                '<rect x="70" y="0" width="60" height="44" rx="6" fill="#1A1A1A"/>'
                '<path d="M74 44 H126 V70 C126 96 190 110 190 170 V446 Q190 476 160 476 H40 Q10 476 10 446 V170 C10 110 74 96 74 70 Z" fill="url(#{i}w)" stroke="#d6d2c8"/>'
                '<text x="100" y="238" text-anchor="middle" font-family="Noto Serif KR, serif" font-size="22" letter-spacing="8" fill="#1A1A1A">SNOW</text>'
                '<text x="100" y="278" text-anchor="middle" font-family="Noto Serif KR, serif" font-size="22" letter-spacing="8" fill="#1A1A1A">RIOT</text>'
                '<rect x="86" y="300" width="28" height="28" fill="#C8102E"/>'
                '<text x="100" y="321" text-anchor="middle" font-family="Noto Serif KR, serif" font-size="18" fill="#F7F5F0">雪</text>')
    elif kind == 'tequila':
        w = h * .62
        vb = (250, 400)
        body = ('<rect x="100" y="0" width="50" height="58" fill="#14070C"/>'
                '<path d="M104 58 H146 V92 C146 104 236 116 236 190 V350 Q236 394 192 394 H58 Q14 394 14 350 V190 C14 116 104 104 104 92 Z" '
                'fill="#FFB3CF" stroke="#14070C" stroke-width="3"/>'
                '<rect x="52" y="196" width="146" height="112" fill="#E1062C"/>'
                '<rect x="60" y="204" width="130" height="96" fill="none" stroke="#FFE3EE" stroke-width="1.5"/>'
                '<text x="125" y="246" text-anchor="middle" font-family="Abril Fatface, serif" font-size="32" fill="#FFE3EE">Feliz</text>'
                '<text x="125" y="280" text-anchor="middle" font-family="Abril Fatface, serif" font-size="32" fill="#FFE3EE">Noche</text>'
                '<rect x="30" y="150" width="12" height="220" fill="#fff" opacity=".35"/>')
    else:  # whisky
        w = h * .4
        vb = (200, 500)
        body = ('<defs><linearGradient id="{i}g" x1="0" x2="1"><stop offset="0" stop-color="#1b120c"/><stop offset=".4" stop-color="#3a2412"/>'
                '<stop offset="1" stop-color="#140d08"/></linearGradient></defs>'
                '<rect x="70" y="0" width="60" height="58" rx="4" fill="#3B2617"/>'
                '<rect x="66" y="52" width="68" height="10" fill="#B08D57"/>'
                '<path d="M76 62 H124 V108 C124 128 192 132 192 170 V482 Q192 496 178 496 H22 Q8 496 8 482 V170 C8 132 76 128 76 108 Z" fill="url(#{i}g)" '
                'stroke="rgba(176,141,87,.5)"/>'
                '<rect x="30" y="236" width="140" height="196" fill="#EDE3D2"/>'
                '<rect x="38" y="244" width="124" height="180" fill="none" stroke="#8C4A1C" stroke-width="1"/>'
                '<text x="100" y="300" text-anchor="middle" font-family="Cinzel, serif" font-size="20" letter-spacing="2" fill="#0D0B0A">STACVORE</text>'
                '<line x1="70" y1="316" x2="130" y2="316" stroke="#8C4A1C"/>'
                '<text x="100" y="342" text-anchor="middle" font-family="Cormorant Garamond, serif" font-style="italic" font-size="13" fill="#3B2617">Single Malt Scotch Whisky</text>'
                '<text x="100" y="362" text-anchor="middle" font-family="Cormorant Garamond, serif" font-style="italic" font-size="13" fill="#3B2617">Aged 10 Years</text>'
                '<text x="100" y="404" text-anchor="middle" font-family="Noto Sans KR, sans-serif" font-size="7" letter-spacing="2" fill="#3B2617">NOCTURNE &amp; CO.</text>'
                '<rect x="22" y="170" width="10" height="310" fill="#fff" opacity=".08"/>')
    body = body.replace('{i}', i)
    sil, (x0, x1, y0, y1), mat, cap = SIL[kind]
    rim = b.get('accent', '#ffffff') if b['key'] != 'snow' else '#ffffff'
    body += cylinder(sil, x0, x1, y0, y1, mat, rim, .55 if b['key'] == 'snow' else 1.0)
    body += cylinder(cap[0], *cap[1], cap[2], '#ffffff', .8)
    return ('<svg width="%s" height="%s" viewBox="0 0 %d %d" xmlns="http://www.w3.org/2000/svg" style="display:block;overflow:visible">%s</svg>'
            % (f(w), f(h), vb[0], vb[1], body))


# ---------------------------------------------------------------- bits
def staff(color, opacity=.35, gap=7, width='100%'):
    lines = ''.join('<div style="height:1px;background:%s;opacity:%s"></div>' % (color, opacity) for _ in range(5))
    return '<div style="width:%s;display:flex;flex-direction:column;gap:%dpx">%s</div>' % (width, gap - 1, lines)


def wordmark(size, color=IVORY, amp=BRASS):
    return ('<span style="%s;font-size:%dpx;letter-spacing:.02em;color:%s;white-space:nowrap">NOCTURNE '
            '<span style="font-style:italic;color:%s">&amp;</span> CO.</span>' % (PLAY, size, color, amp))


def page(title, w, h, root, lang='en', body_bg=BLACK, css=''):
    return ('<!doctype html>\n<html lang="%s">\n<head>\n<meta charset="utf-8">\n<title>%s</title>\n'
            '<script src="./support.js"></script>\n</head>\n<body>\n<x-dc>\n<helmet>\n%s\n<style>\n'
            'body{margin:0;background:%s;word-break:keep-all}\na{color:inherit;text-decoration:none}\n%s\n%s</style>\n</helmet>\n%s\n</x-dc>\n'
            '<script type="text/x-dc" data-dc-script data-props=\'{"$preview":{"width":%d,"height":%d}}\'>\n'
            'class Component extends DCLogic { renderVals() { return {}; } }\n</script>\n</body>\n</html>\n'
            % (lang, title, FONTS, body_bg, grain_css(.09, .35 if body_bg != '#F7F5F0' else 0), css, root, w, h))


def write(name, text):
    with open(os.path.join(OUT, name), 'w') as fh:
        fh.write(text)


def side_of(b):
    return 'SIDE A' if b['track'][0] == 'A' else 'SIDE B'


# ---------------------------------------------------------------- banners
def banner(b):
    disc_base = b.get('disc', '#111113')
    copy = BREAKS.get(b['key'], b['copy']) + ('<br>' + b['copy2'] if b.get('copy2') else '')
    copy_font = b['font'] if b['key'] not in ('snow', 'stac') else (
        KSERIF + ';font-weight:300' if b['key'] == 'snow' else "font-family:'Cormorant Garamond',serif;font-style:italic")
    copy_size = {'gin': 50, 'fizz': 58, 'feliz': 34, 'snow': 40, 'glow': 38, 'stac': 44}[b['key']]
    up = 'text-transform:uppercase;' if b['key'] in ('gin', 'fizz') else ''
    notes = ('<span style="display:flex;flex-direction:column;align-items:flex-end;gap:6px">'
             '<span style="display:flex;gap:22px">%s</span><span style="letter-spacing:.04em">%s</span></span>'
             % (''.join('<span>%s</span>' % n for n in b['notes']), b['notes_ko']))
    root = (
        '<div style="width:1080px;height:1080px;box-sizing:border-box;position:relative;overflow:hidden;background:%(bg)s;color:%(fg)s;%(ks)s">'
        # record + product
        '<div style="position:absolute;left:520px;top:140px;width:760px;height:760px">%(disc)s</div>'
        '<div style="position:absolute;left:%(bx)spx;bottom:180px;filter:drop-shadow(0 30px 40px rgba(0,0,0,.45))">%(bottle)s</div>'
        # header
        '<div style="position:absolute;left:72px;right:72px;top:60px;display:flex;justify-content:space-between;align-items:baseline;'
        'font-size:14px;letter-spacing:.28em;color:%(sub)s">'
        '<span>%(wm)s</span><span>%(side)s · TRACK %(track)s<span style="letter-spacing:.04em;opacity:.8"> · %(side_ko)s %(trk_no)s번</span></span><span>%(abv)s ABV</span></div>'
        '<div style="position:absolute;left:72px;right:72px;top:100px;height:1px;background:%(sub)s;opacity:.4"></div>'
        # text
        '<div style="position:absolute;left:72px;top:170px;width:440px;display:flex;flex-direction:column;gap:30px">'
        '<span style="font-size:14px;letter-spacing:.3em;color:%(accent)s">%(type)s<span style="letter-spacing:.04em"> · %(type_ko)s</span></span>'
        '<h1 style="margin:0;%(font)s;font-weight:400;font-size:%(size)spx;line-height:%(lh)s">%(html)s</h1>'
        '<p style="margin:0;%(cf)s;%(up)sfont-size:%(cs)spx;line-height:1.12">%(copy)s</p>'
        '<p style="margin:0;font-size:20px;font-weight:300;color:%(sub)s;line-height:1.6">%(ko)s</p>'
        '</div>'
        # staff + marking
        '<div style="position:absolute;left:72px;right:72px;bottom:64px;display:flex;flex-direction:column;gap:16px">'
        '<div style="display:flex;justify-content:space-between;align-items:flex-end">'
        '<span style="%(play)s;font-style:italic;font-size:26px;color:%(fg)s">%(mark)s '
        '<span style="%(ks)s;font-style:normal;font-size:15px;color:%(sub)s;letter-spacing:.04em">— %(mark_ko)s</span></span>'
        '<span style="font-size:13px;letter-spacing:.2em;color:%(sub)s">%(notes)s</span></div>'
        '%(staff)s</div>'
        '</div>') % dict(
        bg=b['bg'], fg=b['fg'], sub=b['sub'], accent=b['accent'], ks=KSANS, play=PLAY,
        disc=disc(760, b['label'], b['label_fg'], base=disc_base, spin=10),
        bottle=bottle(b, {'gin': 560, 'can': 470, 'makgeolli': 560, 'tequila': 450, 'whisky': 600}[b['kind']]),
        bx={'gin': 760, 'can': 760, 'makgeolli': 770, 'tequila': 740, 'whisky': 780}[b['kind']],
        wm=wordmark(17, b['fg'], b['accent']), side=side_of(b), track=b['track'], side_ko=b['track'][0] + '면', trk_no=b['track'][1], abv=b['abv'], type=b['type'], type_ko=b['type_ko'],
        font=b['font'], size=b['size'], lh=b['lh'], html=b['html'], cf=copy_font, up=up, cs=copy_size, copy=copy,
        ko=b['ko'], mark=b['mark'], mark_ko=b['mark_ko'], notes=notes, staff=staff(b['fg'], .3))
    return root


BREAKS = {'gin': 'Not every gin<br>plays it safe.', 'fizz': 'Crack it open.<br>The night just started.',
          'feliz': "Made for nights<br>that don't end early.", 'snow': 'Pure white.<br>Then, a whisper.',
          'glow': 'Hot wine<br>for cold cities.'}


FILES = {'gin': 'Banner_RedNoelGin', 'fizz': 'Banner_MidnightFizz', 'snow': 'Banner_SnowRiot',
         'glow': 'Banner_GlowWine', 'feliz': 'Banner_FelizNoche', 'stac': 'Banner_Stacvore'}


def tracklist_rows(brands, dark, compact=False):
    fg = IVORY if dark else BLACK
    sub = MUTE_D if dark else MUTE_L
    line = '#2A2A2D' if dark else '#CFC6B6'
    rows = []
    for b in brands:
        nm = b['name'] if b['upper'] else b['name'].title()
        rows.append(
            '<div style="display:flex;gap:28px;align-items:center;padding:%dpx 0;border-top:1px solid %s">'
            '<span style="%s;font-style:italic;font-size:%dpx;color:%s;width:70px;flex:none">%s</span>'
            '<div style="width:%dpx;height:%dpx;flex:none">%s</div>'
            '<div style="flex:1;min-width:0;display:flex;flex-direction:column;gap:8px">'
            '<span style="%s;font-size:%dpx;line-height:1;color:%s">%s</span>'
            '<span style="font-size:15px;color:%s;letter-spacing:.04em">%s · %s</span>'
            '<span style="%s;font-style:italic;font-size:%dpx;color:%s;line-height:1.3">%s</span>'
            '<span style="font-size:16px;color:%s">%s</span>'
            '</div>'
            '<div style="text-align:right;flex:none;display:flex;flex-direction:column;gap:6px">'
            '<span style="%s;font-style:italic;font-size:18px;color:%s">%s</span>'
            '<span style="font-size:13px;color:%s">%s</span></div>'
            '</div>' % (
                44 if compact else 52, line, PLAY, 48, BRASS, b['track'],
                124, 124, disc(124, b['label'], b['label_fg'], base=b.get('disc', '#111113')),
                b['font'], 46 if b['key'] != 'stac' else 38, fg if b['key'] != 'snow' else fg, nm,
                sub, b['type_ko'], b['abv'],
                PLAY, 22, fg, b['copy'], sub, b['ko'],
                PLAY, BRASS, b['mark'], sub, b['mark_ko']))
    return ''.join(rows)


def card(n, inner, dark=True):
    bg = BLACK if dark else IVORY
    fg = IVORY if dark else BLACK
    sub = MUTE_D if dark else MUTE_L
    return ('<div style="width:1080px;height:1350px;box-sizing:border-box;position:relative;overflow:hidden;background:%s;color:%s;%s">'
            '<div style="position:absolute;left:80px;right:80px;top:64px;display:flex;justify-content:space-between;align-items:baseline;'
            'font-size:14px;letter-spacing:.28em;color:%s"><span>%s</span><span>LINER NOTES<span style="letter-spacing:.04em;opacity:.8"> · 레코드 속지</span></span><span>%02d / 04</span></div>'
            '<div style="position:absolute;left:80px;right:80px;top:104px;height:1px;background:%s;opacity:.35"></div>'
            '%s</div>' % (bg, fg, KSANS, sub, wordmark(17, fg), n, sub, inner))


WEDGES = [b['label'] if b['key'] != 'snow' else '#F7F5F0' for b in SIDE_A + SIDE_B]


def build_cards():
    c1 = card(1, (
        '<div style="position:absolute;left:150px;top:170px">%s</div>'
        '<div style="position:absolute;left:80px;right:80px;top:1000px;display:flex;flex-direction:column;gap:22px">'
        '<span style="font-size:15px;letter-spacing:.3em;color:%s">SIDE A · SIDE B — 6 TRACKS<span style="letter-spacing:.04em;opacity:.8"> · A면·B면, 여섯 트랙</span></span>'
        '<h1 style="margin:0;%s;font-weight:400;font-size:64px;line-height:1.2">6가지 기분, 6곡의 노래</h1>'
        '<p style="margin:0;%s;font-style:italic;font-size:40px;color:%s">Pour the mood. '
        '<span style="%s;font-style:normal;font-size:20px;color:%s">— 기분을 따르세요.</span></p>'
        '</div>'
        '<div style="position:absolute;left:80px;right:80px;bottom:64px;display:flex;justify-content:space-between;font-size:18px;color:%s">'
        '<span>오늘 기분엔 어떤 한 잔이 어울릴까요?</span><span>옆으로 넘겨서 확인하기 →</span></div>'
    ) % (disc(780, wedges=WEDGES), BRASS, KSERIF, PLAY, BRASS, KSANS, MUTE_D, MUTE_D))

    def side(n, label, title, brands, dark):
        sub = MUTE_D if dark else MUTE_L
        return card(n, (
            '<div style="position:absolute;left:80px;right:80px;top:170px;display:flex;flex-direction:column;gap:20px">'
            '<span style="%s;font-style:italic;font-size:30px;color:%s">%s</span>'
            '<h1 style="margin:0;%s;font-weight:400;font-size:58px;line-height:1.25">%s</h1>'
            '%s</div>'
            '<div style="position:absolute;left:80px;right:80px;top:400px">%s</div>'
            '<div style="position:absolute;left:80px;right:80px;bottom:64px;text-align:right;font-size:18px;color:%s">%s</div>'
        ) % (PLAY, BRASS, label, KSERIF, title, staff(BLACK if not dark else IVORY, .3, 8),
             tracklist_rows(brands, dark), sub,
             '다음 장: 고요하고 따뜻한 기분 →' if n == 2 else '다음 장: 마무리 →'), dark)

    c2 = side(2, 'Side A — bold moods <span style="%s;font-style:normal;font-size:18px">· 대담한 기분</span>' % KSANS,
              '짜릿하고 대담한 기분엔', SIDE_A, False)
    c3 = side(3, 'Side B — quiet moods <span style="%s;font-style:normal;font-size:18px">· 고요한 기분</span>' % KSANS,
              '고요하고 따뜻한 기분엔', SIDE_B, False)

    names = ' · '.join(b['name'] for b in SIDE_A + SIDE_B)
    c4 = card(4, (
        '<div style="position:absolute;left:80px;right:80px;top:190px;display:flex;flex-direction:column;gap:26px">'
        '<p style="margin:0;%s;font-style:italic;font-size:40px;color:%s">Every mood has its own song.</p>'
        '<p style="margin:0;font-size:20px;color:%s">모든 기분에는 저마다의 노래가 있어요.</p>'
        '%s'
        '<h1 style="margin:16px 0 0;%s;font-weight:400;font-size:112px;line-height:1.02">Pour the mood.<br>'
        '<span style="font-style:italic;color:%s">Play the moment.</span></h1>'
        '<p style="margin:0;font-size:24px;color:%s">기분을 따르고, 순간을 연주하세요.</p></div>'
        '<div style="position:absolute;left:140px;top:860px">%s</div>'
        '<div style="position:absolute;left:0;right:0;bottom:0;height:260px;background:linear-gradient(180deg,rgba(11,11,12,0),%s 70%%)"></div>'
        '<div style="position:absolute;left:80px;right:80px;bottom:64px;display:flex;flex-direction:column;gap:14px;align-items:center">'
        '%s<span style="font-size:13px;letter-spacing:.2em;color:%s;text-align:center">%s</span></div>'
    ) % (PLAY, BRASS, MUTE_D, staff(IVORY, .25, 8), PLAY, BRASS, MUTE_D, disc(800, wedges=WEDGES, spin=60), BLACK,
         wordmark(40), MUTE_D, names))
    for n, c in enumerate([c1, c2, c3, c4], 1):
        write('Card_%02d.dc.html' % n, page('카드뉴스 %d' % n, 1080, 1350, c, 'ko'))


def build_main():
    rows = ''
    for b in SIDE_A + SIDE_B:
        rows += ('<div style="display:flex;gap:18px;align-items:baseline;padding:9px 0;border-top:1px solid #222225">'
                 '<span style="%s;font-style:italic;color:%s;width:34px">%s</span>'
                 '<span style="flex:1;letter-spacing:.16em">%s</span>'
                 '<span style="%s;font-style:italic;color:%s">%s <span style="%s;font-style:normal;font-size:11px">%s</span></span></div>'
                 % (PLAY, BRASS, b['track'], b['name'], PLAY, MUTE_D, b['mark'], KSANS, b['mark_ko']))
    root = (
        '<div style="width:1080px;height:1080px;box-sizing:border-box;position:relative;overflow:hidden;background:%s;color:%s;%s">'
        '<div style="position:absolute;left:470px;top:250px">%s</div>'
        '<div style="position:absolute;left:72px;right:72px;top:60px;display:flex;justify-content:space-between;font-size:14px;'
        'letter-spacing:.28em;color:%s"><span>SIX MOODS · ONE HOUSE<span style="letter-spacing:.04em;opacity:.8"> · 여섯 기분, 하나의 집</span></span><span>THE ALBUM<span style="letter-spacing:.04em;opacity:.8"> · 앨범</span></span><span>EST. 2026</span></div>'
        '<div style="position:absolute;left:72px;right:72px;top:100px;height:1px;background:#2A2A2D"></div>'
        '<div style="position:absolute;left:72px;top:150px">'
        '<h1 style="margin:0;%s;font-weight:400;font-size:112px;line-height:.98">NOCTURNE<br>'
        '<span style="font-style:italic;color:%s">&amp;</span> CO.</h1></div>'
        '<div style="position:absolute;left:72px;top:440px;width:420px;display:flex;flex-direction:column;gap:14px">'
        '<p style="margin:0;%s;font-size:34px;line-height:1.25">Pour the mood.<br><span style="font-style:italic;color:%s">Play the moment.</span></p>'
        '<p style="margin:0;font-size:17px;color:%s">기분을 따르고, 순간을 연주하세요.</p>'
        '<p style="margin:10px 0 0;%s;font-style:italic;font-size:19px;color:%s">Every mood has its own song.</p>'
        '<p style="margin:0;font-size:15px;color:%s">모든 기분에는 저마다의 노래가 있어요.</p></div>'
        '<div style="position:absolute;left:72px;bottom:64px;width:400px;font-size:13px;color:%s">%s</div>'
        '</div>') % (BLACK, IVORY, KSANS, disc(820, wedges=WEDGES, spin=-20), MUTE_D, PLAY, BRASS,
                     PLAY, BRASS, MUTE_D, PLAY, IVORY, MUTE_D, IVORY, rows)
    write('Main.dc.html', page('NOCTURNE &amp; CO. 메인 배너', 1080, 1080, root))


# ---------------------------------------------------------------- detail
def build_detail():
    s = B['stac']
    fg, sub, acc, bg = s['fg'], s['sub'], s['accent'], s['bg']
    cin = "font-family:'Cinzel',serif"
    cor = "font-family:'Cormorant Garamond',serif"

    def sec(no, title, title_ko, body):
        return ('<div style="padding:90px 72px;display:flex;flex-direction:column;gap:36px;border-top:1px solid #241d17">'
                '<div style="display:flex;align-items:baseline;gap:22px">'
                '<span style="%s;font-style:italic;font-size:46px;color:%s">%s</span>'
                '<span style="%s;font-size:22px;letter-spacing:.24em">%s</span>'
                '<span style="font-size:15px;color:%s">%s</span></div>%s%s</div>'
                % (PLAY, acc, no, cin, title, sub, title_ko, staff(acc, .3, 7), body))

    notes = ''.join(
        '<div style="display:flex;gap:30px;padding:26px 0;border-bottom:1px solid #241d17">'
        '<span style="%s;letter-spacing:.2em;font-size:15px;color:%s;width:150px;flex:none">%s <span style="font-family:\'Noto Sans KR\',sans-serif;letter-spacing:0;font-size:13px">%s</span></span>'
        '<span style="font-size:19px;line-height:1.6">%s</span></div>' % (cin, acc, k, kk, v)
        for k, kk, v in [('NOSE', '향', '진한 피트 연기, 젖은 바위, 바다 소금기'), ('PALATE', '맛', '다크 초콜릿, 구운 오크, 은은한 단맛'),
                     ('FINISH', '여운', '길게 남는 스모키한 여운, 따뜻하고 느리게')])
    craft = ''.join(
        '<div style="display:flex;gap:30px;align-items:flex-start">'
        '<span style="%s;font-size:40px;color:%s;width:60px;flex:none;line-height:1">%s</span>'
        '<div style="display:flex;flex-direction:column;gap:8px"><span style="%s;font-size:24px">%s</span>'
        '<span style="font-size:17px;color:%s;line-height:1.7">%s</span></div></div>' % (cin, acc, n, KSERIF, t, sub, d)
        for n, t, d in [('I', '피트로 말리다', '보리를 가마에서 피트 연기로 말려 깊은 스모크 향을 입힙니다.'),
                        ('II', '구리 증류기로 두 번', '구리 단식 증류기에서 두 번 증류해 묵직한 바디를 만듭니다.'),
                        ('III', '오크통에서 10년', '바닷바람이 닿는 저장고에서 10년, 천천히 호박색으로 익어갑니다.')])
    spec = ''.join(
        '<div style="display:flex;padding:20px 0;border-bottom:1px solid #241d17;font-size:18px">'
        '<span style="width:200px;color:%s">%s</span><span>%s</span></div>' % (sub, k, v)
        for k, v in [('종류', '싱글몰트 스카치 위스키 (아일라 스타일)'), ('숙성', '10년'), ('도수', '46%'),
                     ('용량', '700ml'), ('추천 음용법', '니트 또는 물 몇 방울'), ('트랙', 'SIDE B · B3 — Lento e profondo (느리게, 그리고 깊게)')])
    root = (
        '<div style="width:860px;box-sizing:border-box;background:%(bg)s;color:%(fg)s;%(ks)s">'
        '<div style="padding:56px 72px 0;display:flex;justify-content:space-between;font-size:14px;letter-spacing:.26em;color:%(sub)s">'
        '<span>%(wm)s</span><span>SIDE B · TRACK B3<span style="letter-spacing:.04em;opacity:.8"> · B면 3번</span></span><span>46%% ABV · 700ML</span></div>'
        '<div style="position:relative;height:1060px;overflow:hidden">'
        '<div style="position:absolute;left:130px;top:150px;width:860px;height:860px">%(disc)s</div>'
        '<div style="position:absolute;left:310px;top:250px;filter:drop-shadow(0 40px 50px rgba(0,0,0,.6))">%(bottle)s</div>'
        '<div style="position:absolute;left:0;right:0;bottom:0;height:200px;background:linear-gradient(180deg,rgba(13,11,10,0),%(bg)s)"></div>'
        '</div>'
        '<div style="padding:0 72px 110px;display:flex;flex-direction:column;gap:24px;align-items:center;text-align:center">'
        '<h1 style="margin:0;%(cin)s;font-weight:400;font-size:92px;letter-spacing:.08em">STACVORE</h1>'
        '<span style="%(cor)s;font-style:italic;font-size:24px;color:%(sub)s">Single Malt Scotch Whisky · Aged 10 Years</span>'
        '<span style="font-size:15px;color:%(sub)s">싱글몰트 스카치 위스키 · 10년 숙성</span>'
        '<div style="width:60px;height:1px;background:%(acc)s;margin:10px 0"></div>'
        '<p style="margin:0;%(cor)s;font-style:italic;font-size:46px;line-height:1.2">Pick a night. Any night.<br>'
        '<span style="color:%(acc)s">Warm, slow, and deeply smoky.</span></p>'
        '<p style="margin:0;font-size:18px;color:%(sub)s">아무 밤이나 골라 보세요. 따뜻하고, 느리고, 깊게 스모키하게.</p></div>'
        '%(s1)s%(s2)s%(s3)s%(s4)s'
        '<div style="padding:110px 72px 70px;display:flex;flex-direction:column;align-items:center;gap:22px;border-top:1px solid #241d17;text-align:center">'
        '<p style="margin:0;%(cor)s;font-style:italic;font-size:40px">Warm, slow, and deeply smoky.</p>'
        '<p style="margin:0;font-size:16px;color:%(sub)s">따뜻하고, 느리고, 깊게 스모키하게.</p>'
        '%(wm2)s'
        '<p style="margin:30px 0 0;font-size:13px;line-height:1.7;color:%(sub)s;max-width:620px">%(notice)s</p></div>'
        '</div>') % dict(
        bg=bg, fg=fg, sub=sub, acc=acc, ks=KSANS, cin=cin, cor=cor, wm=wordmark(17, fg, acc),
        disc=disc(860, s['label'], s['label_fg'], base='#120e0b', spin=-30),
        bottle=bottle(s, 600),
        s1=sec('01', 'NAME', '이름', '<div style="display:flex;flex-direction:column;gap:18px"><span style="%s;font-size:44px">Stac + Mhòr</span>'
               '<p style="margin:0;font-size:18px;line-height:1.85;color:%s">게일어로 \'바위 기둥\'과 \'거대한\'. 거친 파도를 맞으면서도 수백 년을 홀로 서 있는 '
               '바위 기둥처럼, 오래 견딘 시간만큼 묵직한 한 잔을 지향합니다.</p></div>' % (cin, sub)),
        s2=sec('02', 'TASTING NOTES', '테이스팅 노트', '<div>%s</div>' % notes),
        s3=sec('03', 'CRAFT', '만드는 법', '<div style="display:flex;flex-direction:column;gap:34px">%s</div>' % craft),
        s4=sec('04', 'SPEC', '제품 정보', '<div>%s</div>' % spec),
        wm2=wordmark(30, fg, acc), notice=NOTICE)
    write('Detail_Stacvore.dc.html', page('STACVORE 상세페이지', 860, 4588, root, 'ko', bg))


# ---------------------------------------------------------------- landing
def build_landing():
    css = ('.lp-wrap{display:flex;flex-wrap:wrap;gap:64px;align-items:center}'
           '.lp-side{flex:1 1 520px;min-width:0}'
           '.lp-row:hover{background:rgba(237,230,218,.04)}')

    def rows(brands):
        out = ''
        for b in brands:
            nm = b['name'] if b['upper'] else b['name'].title()
            out += ('<div class="lp-row" style="display:flex;gap:24px;align-items:center;padding:30px 12px;border-top:1px solid #222225">'
                    '<span style="%s;font-style:italic;font-size:30px;color:%s;width:48px;flex:none">%s</span>'
                    '<div style="width:72px;height:72px;flex:none">%s</div>'
                    '<div style="flex:1;min-width:0;display:flex;flex-direction:column;gap:6px">'
                    '<span style="%s;font-size:34px;line-height:1;color:%s">%s</span>'
                    '<span style="%s;font-style:italic;font-size:19px">%s</span>'
                    '<span style="font-size:14px;color:%s">%s</span></div>'
                    '<div style="text-align:right;flex:none;display:flex;flex-direction:column;gap:4px;font-size:13px;color:%s">'
                    '<span>%s · %s</span><span style="%s;font-style:italic;font-size:16px;color:%s">%s</span><span>%s</span></div></div>'
                    % (PLAY, BRASS, b['track'], disc(72, b['label'], b['label_fg'], base=b.get('disc', '#111113')),
                       b['font'], IVORY if b['key'] not in ('gin', 'feliz') else b['accent'] if b['key'] == 'gin' else '#FF3E8A', nm,
                       PLAY, b['copy'], MUTE_D, b['ko'], MUTE_D, b['type_ko'], b['abv'], PLAY, BRASS, b['mark'], b['mark_ko']))
        return out

    s = B['stac']
    root = (
        '<div style="width:100%%;box-sizing:border-box;background:%(bk)s;color:%(iv)s;%(ks)s;overflow:hidden">'
        '<div style="display:flex;flex-wrap:wrap;gap:16px;justify-content:space-between;align-items:center;padding:28px 64px;border-bottom:1px solid #1E1E21">'
        '%(wm)s<div style="display:flex;gap:32px;font-size:14px;letter-spacing:.16em">'
        '<a href="#album">THE ALBUM</a><a href="#manifesto">MANIFESTO</a><a href="#stacvore">STACVORE</a></div></div>'
        # hero
        '<div class="lp-wrap" style="padding:110px 64px 120px;position:relative">'
        '<div class="lp-side" style="display:flex;flex-direction:column;gap:30px;position:relative;z-index:1">'
        '<span style="font-size:14px;letter-spacing:.34em;color:%(br)s">SIX MOODS · ONE HOUSE · THE ALBUM<span style="letter-spacing:.04em;opacity:.8"> · 여섯 기분, 하나의 집, 한 장의 앨범</span></span>'
        '<h1 style="margin:0;%(pl)s;font-weight:400;font-size:100px;line-height:.98;letter-spacing:-.02em">Pour the mood.<br>'
        '<span style="font-style:italic;color:%(br)s">Play the moment.</span></h1>'
        '<p style="margin:0;font-size:21px;color:%(md)s;line-height:1.7">기분을 따르고, 순간을 연주하세요.<br>'
        '<span style="%(pl)s;font-style:italic;color:%(iv)s">Every mood has its own song.</span> — 모든 기분에는 저마다의 노래가 있어요.</p>'
        '<div style="display:flex;gap:16px;flex-wrap:wrap"><a href="#album" style="padding:20px 40px;border:1px solid %(br)s;color:%(br)s;'
        'font-size:15px;letter-spacing:.2em">트랙리스트 보기</a></div></div>'
        '<div style="flex:0 1 520px;min-width:0;display:flex;justify-content:center"><div style="width:520px;max-width:100%%">%(disc)s</div></div>'
        '</div>'
        '<div style="padding:0 64px">%(staff)s</div>'
        # album
        '<div id="album" style="padding:110px 64px;display:flex;flex-direction:column;gap:56px">'
        '<div style="display:flex;flex-direction:column;gap:14px"><span style="font-size:13px;letter-spacing:.34em;color:%(br)s">THE ALBUM — 6 TRACKS<span style="letter-spacing:.04em;opacity:.8"> · 앨범, 여섯 트랙</span></span>'
        '<h2 style="margin:0;%(ksr)s;font-weight:400;font-size:52px">여섯 개의 술, 여섯 개의 곡</h2></div>'
        '<div style="display:flex;flex-wrap:wrap;gap:64px">'
        '<div style="flex:1 1 520px;min-width:0"><p style="margin:0 0 18px;%(pl)s;font-style:italic;font-size:26px;color:%(br)s">Side A — bold moods '
        '<span style="%(ks)s;font-style:normal;font-size:15px;color:%(md)s">· 짜릿하고 대담한 기분</span></p>%(ra)s</div>'
        '<div style="flex:1 1 520px;min-width:0"><p style="margin:0 0 18px;%(pl)s;font-style:italic;font-size:26px;color:%(br)s">Side B — quiet moods '
        '<span style="%(ks)s;font-style:normal;font-size:15px;color:%(md)s">· 고요하고 따뜻한 기분</span></p>%(rb)s</div>'
        '</div></div>'
        # manifesto
        '<div id="manifesto" style="padding:140px 64px;background:%(iv)s;color:%(bk)s;display:flex;flex-direction:column;gap:40px;align-items:center;text-align:center">'
        '<span style="font-size:13px;letter-spacing:.34em;color:#7A6440">MANIFESTO · LINER NOTES<span style="letter-spacing:.04em;opacity:.8"> · 선언문 · 레코드 속지</span></span>'
        '<div style="width:min(720px,100%%)">%(staff2)s</div>'
        '<p style="margin:0;%(ksr)s;font-size:44px;line-height:1.55;max-width:900px">술은 밤에만 마시는 게 아니라,<br>기분이 있는 순간마다 '
        '<span style="%(pl)s;font-style:italic;color:#7A6440">연주</span>하는 것.</p>'
        '<p style="margin:0;font-size:18px;line-height:1.9;color:#5A544B;max-width:680px">NOCTURNE(야상곡)은 밤의 곡이지만, 서정적인 음악 그 자체를 뜻하기도 합니다. '
        '우리는 기분마다 다른 곡을 한 잔에 담습니다.</p></div>'
        # featured
        '<div id="stacvore" class="lp-wrap" style="padding:130px 64px;background:%(sbg)s">'
        '<div style="flex:0 1 520px;min-width:0;position:relative;height:640px;display:flex;justify-content:center">'
        '<div style="position:absolute;left:50%%;top:20px;transform:translateX(-50%%);width:600px;opacity:.9">%(sdisc)s</div>'
        '<div style="position:relative;top:60px;filter:drop-shadow(0 30px 40px rgba(0,0,0,.6))">%(sbottle)s</div></div>'
        '<div class="lp-side" style="display:flex;flex-direction:column;gap:26px">'
        '<span style="font-size:13px;letter-spacing:.34em;color:%(br)s">FEATURED · SIDE B · TRACK B3<span style="letter-spacing:.04em;opacity:.8"> · 추천 · B면 3번 트랙</span></span>'
        '<h2 style="margin:0;font-family:\'Cinzel\',serif;font-weight:400;font-size:84px;letter-spacing:.08em;color:%(sfg)s">STACVORE</h2>'
        '<p style="margin:0;font-family:\'Cormorant Garamond\',serif;font-style:italic;font-size:44px;line-height:1.2;color:%(sfg)s">Pick a night. Any night.</p>'
        '<p style="margin:0;font-size:18px;color:%(ssub)s;line-height:1.8">아무 밤이나 골라 보세요. 게일어로 \'거대한 바위 기둥\'. 피트 연기, 바다 소금기, '
        '다크 초콜릿. 따뜻하고, 느리고, 깊게 스모키하게.</p>'
        '<span style="%(pl)s;font-style:italic;font-size:20px;color:%(br)s">Lento e profondo <span style="%(ks)s;font-style:normal;font-size:14px;color:%(ssub)s">— 느리게, 그리고 깊게</span></span>'
        '</div></div>'
        # footer
        '<div style="padding:80px 64px 60px;display:flex;flex-direction:column;gap:24px;border-top:1px solid #1E1E21">'
        '<div style="display:flex;flex-wrap:wrap;gap:20px;justify-content:space-between;align-items:baseline">%(wm2)s'
        '<span style="%(pl)s;font-style:italic;font-size:22px;color:%(br)s">Pour the mood. Play the moment. <span style="%(ks)s;font-style:normal;font-size:15px;color:%(md)s">— 기분을 따르고, 순간을 연주하세요.</span></span></div>'
        '<p style="margin:0;font-size:13px;color:%(md)s;line-height:1.7">%(notice)s</p></div>'
        '</div>') % dict(
        bk=BLACK, iv=IVORY, br=BRASS, md=MUTE_D, ks=KSANS, ksr=KSERIF, pl=PLAY,
        wm=wordmark(26), wm2=wordmark(34), disc=disc(520, wedges=WEDGES, spin=20),
        staff=staff(IVORY, .2, 9), staff2=staff(BLACK, .35, 9), ra=rows(SIDE_A), rb=rows(SIDE_B),
        sbg=s['bg'], sfg=s['fg'], ssub=s['sub'],
        sdisc=disc(600, s['label'], s['label_fg'], base='#120e0b'),
        sbottle=bottle(s, 540), notice=NOTICE)
    write('Landing.dc.html', page('NOCTURNE &amp; CO. 랜딩페이지', 1440, 3622, root, 'ko', BLACK, css))


def main():
    for k, fn in FILES.items():
        title = '%s 배너' % B[k]['name']
        write(fn + '.dc.html', page(title, 1080, 1080, banner(B[k])))
    build_main()
    build_cards()
    build_detail()
    build_landing()
    print('wrote', OUT)


if __name__ == '__main__':
    main()
