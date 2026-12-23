"""Promotional banners — one per product (NOCTURNE 6 · MUON 3 · RANOK 1), 1080×1080.

Owner request (2026-12-10): banners like the shared commerce references — a promo headline, a discount
badge, price and period — not just a product photo. Each banner uses a different reference layout
(editorial bold, cut-paper collage, arch, marquee sign, bubble type, magazine cover, swiss grid …).

Rules kept: no invented numbers (price / discount / dates are [placeholders]), every English line has a
Korean line, no Christmas motifs, liquor banners carry the fictional-brand + drinking notice.
Promo labels (NEW RELEASE, QUIET HOURS …) are proposals: candidates are listed in PROMO_COPY_CANDIDATES.

Run: python3 generators/promo/build.py   (writes canvases/<brand>/Promo_*.dc.html and adds them to canvas.json)
"""
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, os.path.join(ROOT, 'generators', 'nocturne'))
sys.path.insert(0, os.path.join(ROOT, 'generators', 'common'))
from photo import find_photo, grain_css  # noqa: E402
import cinematic  # noqa: E402  (label positions for photos whose label is not printed yet)
from facts import LIQUOR, MUON as MUON_F, RANOK as RANOK_F  # noqa: E402


def pick(brand, *names):
    """First photo that exists (new GPT shots first, current ones as fallback)."""
    for n in names:
        if find_photo(brand, n):
            return n
    return names[-1]

NOTICE_LIQUOR = ('※ 포트폴리오용 가상 브랜드입니다. 과도한 음주는 건강에 해로우며, '
                 '임신 중 음주는 태아의 건강을 해칠 수 있습니다.')
NOTICE_OTHER = '※ 포트폴리오용 가상 브랜드입니다. 제품 정보는 비슷한 실제 판매 상품을 참고했습니다.'
PERIOD = '[MM.DD] – [MM.DD]'

FONTS = ('<link href="https://fonts.googleapis.com/css2?family=Anton&family=Bebas+Neue&family=Archivo+Black'
         '&family=Abril+Fatface&family=Bagel+Fat+One&family=Cinzel:wght@400;600&family=Kaushan+Script&family=Playfair+Display:ital,wght@0,400;0,700;1,400'
         '&family=Cormorant+Garamond:ital,wght@0,300;0,400;0,500;0,600;0,700;1,300;1,400;1,500;1,600&family=Marcellus&family=Inter:wght@400;600;800'
         '&family=Noto+Sans+KR:wght@300;400;500;700;900&family=Noto+Serif+KR:wght@300;400;600&display=swap" rel="stylesheet">')

KS = "font-family:'Noto Sans KR',sans-serif"
KSER = "font-family:'Noto Serif KR',serif"

# promo label candidates (EN — KO); the first one is used in the draft, the owner picks
PROMO_COPY_CANDIDATES = {
    'gin': [('NEW RELEASE', '신제품 출시'), ('LAUNCH WEEK', '런칭 위크'), ('FIRST BATCH', '첫 생산분')],
    'fizz': [('OPEN AT MIDNIGHT', '자정에 따는 캔'), ('OPEN NOW', '지금 오픈'), ('ICE COLD', '아주 차갑게')],
    'snow': [('LIMITED EDITION', '한정판'), ('FIRST POUR', '첫 잔 기획전'), ('WHITE WEEK', '화이트 위크')],
    'glow': [('HOT WINE NIGHTS', '따뜻한 와인의 밤'), ('WARM IT UP', '데워 마시는 와인'), ('COLD CITY', '차가운 도시')],
    'feliz': [('PARTY WEEK', '파티 위크'), ('LATE NIGHT', '늦은 밤'), ('FIESTA', '피에스타')],
    'stac': [('LIMITED RELEASE', '한정 출시'), ("COLLECTOR'S PICK", '컬렉터 추천'), ('SMOKE SEASON', '스모크 시즌')],
    'still': [('QUIET HOURS', '고요한 시간'), ('SCENT WEEK', '향기 주간')],
    'supper': [('TABLE FOR ONE', '나를 위한 식탁'), ('TABLE WEEK', '테이블 위크'), ('NEW SET', '새 구성')],
    'glowlamp': [('NEW LIGHT', '새 조명 출시'), ('EVENING LIGHT', '저녁의 빛'), ('LIGHT WEEK', '라이트 위크')],
    'ranok': [('PRIVATE POOL VILLA', '프라이빗 풀빌라'), ('OCEAN VIEW STAY', '오션뷰 독채'), ('SLOW MORNING', '느린 아침')],
}


def P(key):
    return PROMO_COPY_CANDIDATES[key][0]


def page(title, root, bg):
    return ('<!doctype html>\n<html lang="ko">\n<head>\n<meta charset="utf-8">\n<title>%s</title>\n'
            '<script src="./support.js"></script>\n</head>\n<body>\n<x-dc>\n<helmet>\n%s\n<style>\n'
            'body{margin:0;background:%s;word-break:keep-all}\n%s\n</style>\n</helmet>\n%s\n</x-dc>\n'
            '<script type="text/x-dc" data-dc-script data-props=\'{"$preview":{"width":1080,"height":1080}}\'>\n'
            'class Component extends DCLogic { renderVals() { return {}; } }\n</script>\n</body>\n</html>\n'
            % (title, FONTS, bg, grain_css(.07), root))


def board(inner, bg, fg):
    return ('<div style="position:relative;width:1080px;height:1080px;overflow:hidden;background:%s;color:%s;%s">%s</div>'
            % (bg, fg, KS, inner))


def notice(text, color, bottom=16):
    return ('<p style="position:absolute;left:40px;right:40px;bottom:%dpx;margin:0;text-align:center;font-size:11px;'
            'line-height:1.4;color:%s;opacity:.8">%s</p>' % (bottom, color, text))


def photo(brand, name, x, y, w, h, size, pos, key=None, extra=''):
    """Photo in a box. size = displayed photo width in px; pos = (left, top) offset of the photo inside the box.
    key: NOCTURNE product whose label is still drawn in code (placed with the same scale/offset)."""
    url = find_photo(brand, name)
    if not url:
        raise SystemExit('missing photo %s/%s' % (brand, name))
    ox, oy = pos
    lab = ''
    if key:
        lab = cinematic.label_overlay(key, size / 1254.0, ox, oy)
    return ('<div style="position:absolute;left:%spx;top:%spx;width:%spx;height:%spx;overflow:hidden;%s">'
            '<div style="position:absolute;left:%spx;top:%spx;width:%spx;height:%spx;background:url(%s) 0 0/100%% 100%% no-repeat"></div>'
            '<div style="position:absolute;inset:0">%s</div></div>'
            % (x, y, w, h, extra, ox, oy, size, size, url, lab))


def sticker(x, y, d, bg, fg, lines, rot=-12, font="'Archivo Black',sans-serif", ring=None):
    inner = ''.join('<div style="%s">%s</div>' % (st, t) for t, st in lines)
    border = 'box-shadow:0 0 0 6px %s inset;' % ring if ring else ''
    return ('<div style="position:absolute;left:%spx;top:%spx;width:%spx;height:%spx;border-radius:50%%;background:%s;color:%s;'
            '%sdisplay:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center;'
            'transform:rotate(%sdeg);font-family:%s;line-height:1;box-shadow:0 18px 40px rgba(0,0,0,.35);%s">%s</div>'
            % (x, y, d, d, bg, fg, border, rot, font, border, inner))


# ───────────────────────── NOCTURNE ─────────────────────────

def gin():
    en, ko = P('gin')
    red = '#FF1F3D'
    inner = (
        photo('nocturne', 'n02_gin', 0, 0, 1080, 1080, 940, (280, 110))
        + '<div style="position:absolute;inset:0;background:linear-gradient(90deg,#070607 0%,rgba(7,6,7,.92) 34%,rgba(7,6,7,.2) 62%,rgba(7,6,7,0) 80%)"></div>'
        + '<div style="position:absolute;left:0;right:0;bottom:0;height:300px;background:linear-gradient(0deg,#070607 10%,rgba(7,6,7,0))"></div>'
        + '<div style="position:absolute;left:64px;top:60px;font-size:13px;letter-spacing:.32em;color:#B9B2B4">NOCTURNE &amp; CO. · CRAFT RED GIN<span style="letter-spacing:.04em"> · 레드 크래프트 진</span></div>'
        + ('<div style="position:absolute;left:64px;top:112px;display:inline-flex;align-items:center;gap:12px;background:%s;color:#fff;padding:10px 18px 10px 16px;'
           'font-family:\'Archivo Black\',sans-serif;font-size:20px;letter-spacing:.08em">%s<span style="%s;font-size:16px;font-weight:700;letter-spacing:0">%s</span></div>' % (red, en, KS, ko))
        + ('<h1 style="position:absolute;left:58px;top:168px;margin:0;font-family:Anton,sans-serif;font-weight:400;font-size:196px;line-height:.9;color:#F6F1F2;letter-spacing:-1px">'
           'RED<br>NOEL<br><span style="color:%s">GIN</span></h1>' % red)
        + sticker(858, 64, 180, red, '#fff', [('SERVE', 'font-size:18px;letter-spacing:.1em'), ('G&amp;T', 'font-family:Anton,sans-serif;font-size:64px;margin:6px 0 2px'),
                                              ('+ CRANBERRY', 'font-size:15px'), ('진토닉으로', '%s;font-size:13px;font-weight:700;margin-top:6px' % KS)], ring='rgba(255,255,255,.55)')
        + '<div style="position:absolute;left:64px;bottom:118px;width:560px">'
          '<p style="margin:0;font-family:Anton,sans-serif;font-size:40px;line-height:1.1;text-transform:uppercase;color:#fff">Not every gin plays it safe.</p>'
          '<p style="margin:10px 0 0;font-size:19px;color:#C9C2C4">모든 진이 무난할 필요는 없죠.</p></div>'
        + ('<div style="position:absolute;left:64px;right:64px;bottom:58px;display:flex;justify-content:space-between;align-items:center;border-top:1px solid rgba(255,255,255,.25);padding-top:14px;font-size:15px;letter-spacing:.12em;color:#E6E0E2">'
           '<span>CRAFT RED GIN</span><span>CRANBERRY · HIBISCUS · PINK PEPPER</span><span>40% ABV · 700ML</span></div>')
        + notice(NOTICE_LIQUOR, '#9A9396'))
    return board(inner, '#070607', '#fff')


def fizz():
    en, ko = P('fizz')
    red, gold = '#E0123F', '#E3C27A'

    def piece(t, bg, fg, font, size, rot, pad='4px 14px'):
        return ('<span style="display:inline-block;background:%s;color:%s;font-family:%s;font-size:%spx;line-height:1;padding:%s;'
                'transform:rotate(%sdeg);margin:0 6px 10px 0;box-shadow:4px 4px 0 rgba(0,0,0,.45)">%s</span>' % (bg, fg, font, size, pad, rot, t))
    A, B_, C, D = "Anton,sans-serif", "'Bebas Neue',sans-serif", "'Abril Fatface',serif", "'Archivo Black',sans-serif"
    head = ('<div style="position:absolute;left:58px;top:150px;width:560px">'
            + piece('C', gold, '#0B0B0C', A, 118, -4) + piece('R', '#F4F1EA', '#0B0B0C', C, 112, 3) + piece('A', red, '#fff', D, 104, -2)
            + piece('C', '#0B0B0C', gold, B_, 128, 5, '4px 14px;outline:3px solid ' + gold) + piece('K', '#F4F1EA', red, A, 118, -6) + '<br>'
            + piece('IT', red, '#fff', B_, 120, 2) + piece('O', gold, '#0B0B0C', C, 112, -5) + piece('P', '#F4F1EA', '#0B0B0C', D, 104, 4)
            + piece('E', '#0B0B0C', '#F4F1EA', A, 118, -3, '4px 14px;outline:3px solid #F4F1EA') + piece('N.', red, '#fff', C, 112, 6)
            + '</div>')
    tape = ('<div style="position:absolute;left:-60px;top:596px;width:1240px;transform:rotate(-7deg);background:%s;color:#0B0B0C;'
            'font-family:\'Archivo Black\',sans-serif;font-size:24px;letter-spacing:.08em;white-space:nowrap;padding:14px 0;overflow:hidden">%s</div>'
            % (gold, (' ✦ %s · <span style="%s;font-weight:900;letter-spacing:0">%s</span> · BLACK CHERRY HIGHBALL' % (en, KS, ko)) * 5))
    inner = (
        '<div style="position:absolute;inset:0;background:repeating-linear-gradient(135deg,#0B0B0C 0 22px,#121113 22px 44px)"></div>'
        + photo('nocturne', 'n03_fizz', 600, 96, 420, 540, 900, (-470, -150), key='fizz',
                extra='transform:rotate(4deg);box-shadow:0 30px 60px rgba(0,0,0,.6);border:14px solid #F4F1EA;border-bottom-width:56px')
        + '<div style="position:absolute;left:640px;top:600px;transform:rotate(4deg);font-family:\'Bebas Neue\',sans-serif;font-size:30px;letter-spacing:.12em;color:#0B0B0C">12:00 AM · WHISKY HIGHBALL</div>'
        + '<div style="position:absolute;left:62px;top:70px;font-size:13px;letter-spacing:.32em;color:#A9A6A0">NOCTURNE &amp; CO. · MIDNIGHT FIZZ<span style="letter-spacing:.04em"> · 위스키 하이볼 캔</span></div>'
        + head + tape
        + '<div style="position:absolute;left:62px;bottom:120px;width:600px">'
          '<p style="margin:0;font-family:\'Bebas Neue\',sans-serif;font-size:54px;line-height:1;color:#F4F1EA">THE NIGHT JUST STARTED.</p>'
          '<p style="margin:10px 0 0;font-size:19px;color:#BDB8AF">캔을 따세요. 밤은 이제 시작이에요.</p></div>'
        + sticker(796, 744, 210, red, '#fff', [('9.5%', 'font-family:Anton,sans-serif;font-size:54px'), ('500ML CAN', 'font-size:20px'), ('얼음 가득, 아주 차갑게', '%s;font-size:12px;font-weight:700;margin-top:8px' % KS)], rot=8)
        + ('<div style="position:absolute;left:62px;right:62px;bottom:58px;display:flex;justify-content:space-between;border-top:1px solid rgba(244,241,234,.25);padding-top:14px;font-size:15px;letter-spacing:.12em;color:#D9D4CB">'
           '<span>12:00 AM</span><span>SCOTCH WHISKY · BLACK CHERRY · 블랙체리</span><span>9.5% ABV · 500ML</span></div>')
        + notice(NOTICE_LIQUOR, '#8E8A84'))
    return board(inner, '#0B0B0C', '#F4F1EA')


def snow():
    en, ko = P('snow')
    red = '#C8102E'
    arch_w, arch_h, ax, ay = 500, 600, 290, 250
    inner = (
        '<div style="position:absolute;inset:0;background:radial-gradient(80% 70% at 50% 45%,#FFFFFF 0%,#EFEBE3 100%)"></div>'
        + '<div style="position:absolute;left:0;right:0;top:58px;text-align:center;font-size:13px;letter-spacing:.34em;color:#8F8A82">SPARKLING MAKGEOLLI<span style="letter-spacing:.04em"> · 스파클링 막걸리</span></div>'
        + ('<div style="position:absolute;left:0;right:0;top:92px;text-align:center"><div style="%s;font-weight:600;font-size:86px;line-height:1;color:#2B2925">%s</div>'
           '<div style="margin-top:12px;font-family:\'Cormorant Garamond\',serif;font-size:24px;letter-spacing:.46em;color:%s">%s</div></div>' % (KSER, ko, red, en))
        + ('<div style="position:absolute;left:%dpx;top:%dpx;width:%dpx;height:%dpx;border-radius:%dpx %dpx 0 0;border:2px solid #CFC6B6;padding:10px;box-sizing:border-box">'
           % (ax - 12, ay - 12, arch_w + 24, arch_h + 24, (arch_w + 24) // 2, (arch_w + 24) // 2) + '</div>')
        + photo('nocturne', 'n05_snow', ax, ay, arch_w, arch_h, 1000, (-500, -200), key='snow',
                extra='border-radius:%dpx %dpx 0 0' % (arch_w // 2, arch_w // 2))
        + ('<div style="position:absolute;left:0;right:0;top:878px;text-align:center">'
           '<div style="%s;font-weight:300;font-size:40px;letter-spacing:.34em;color:#2B2925">SNOW RIOT</div>'
           '<div style="margin-top:12px;font-size:20px;font-weight:700;color:%s">Pure white. Then, a whisper. <span style="font-weight:500;color:#7D776E">— 완전한 하양. 그리고, 속삭임.</span></div>'
           '<div style="margin-top:8px;font-size:15px;letter-spacing:.1em;color:#7D776E">쌀 · 누룩 · 천연 탄산 · 6.5%% · 935ML</div></div>' % (KSER, red))
        + notice(NOTICE_LIQUOR, '#9B958B'))
    return board(inner, '#F4F1EA', '#2B2925')


def glow():
    """Typographic poster: the confirmed copy as a giant stacked headline over a night skyline, hanging price tag."""
    en, ko = P('glow')
    orange, cream, wine = '#E8743B', '#F6DCC8', '#5A0F1F'
    import random as _r
    rnd = _r.Random(7)
    sky = ''
    x = 0
    while x < 1080:
        w = rnd.choice([60, 80, 100, 120]); h = rnd.choice([90, 130, 170, 210, 250])
        wins = ''.join('<span style="position:absolute;left:%dpx;top:%dpx;width:8px;height:12px;background:%s"></span>'
                       % (rnd.randrange(8, w - 14), rnd.randrange(14, h - 20), rnd.choice(['#F2A65A', '#F6DCC8', '#3A0A14', '#3A0A14']))
                       for _ in range(w // 16))
        sky += '<div style="position:absolute;left:%dpx;bottom:0;width:%dpx;height:%dpx;background:#22060C">%s</div>' % (x, w - 4, h, wins)
        x += w
    tag = ('<div style="position:absolute;left:800px;top:120px;width:240px;height:400px;transform:rotate(6deg);transform-origin:50%% 0">'
           '<div style="position:absolute;left:118px;top:-150px;width:2px;height:160px;background:%s;opacity:.7"></div>'
           '<div style="position:absolute;inset:0;background:%s;clip-path:polygon(20%% 0,80%% 0,100%% 14%%,100%% 100%%,0 100%%,0 14%%);'
           'box-shadow:0 20px 40px rgba(0,0,0,.4)"></div>'
           '<div style="position:absolute;left:106px;top:22px;width:28px;height:28px;border-radius:50%%;background:%s"></div>'
           '<div style="position:absolute;left:0;right:0;top:74px;text-align:center;color:%s">'
           '<div style="font-family:\'Archivo Black\',sans-serif;font-size:30px;line-height:1">%s</div>'
           '<div style="margin-top:6px;%s;font-weight:900;font-size:20px">%s</div>'
           '<div style="margin:22px auto 0;width:170px;border-top:2px dashed rgba(42,7,16,.35)"></div>'
           '<div style="margin-top:18px;font-family:\'Archivo Black\',sans-serif;font-size:18px">SERVE AT</div>'
           '<div style="font-family:Anton,sans-serif;font-size:76px;line-height:1">70°C</div>'
           '<div style="margin-top:14px;font-family:\'Archivo Black\',sans-serif;font-size:20px">%s · %s</div>'
           '<div style="margin-top:4px;%s;font-size:13px;font-weight:700">김이 오를 때까지 데워서</div></div></div>'
           % (cream, orange, wine, '#2A0710', en, KS, ko, LIQUOR['glow']['vol'].upper(), LIQUOR['glow']['abv'], KS))
    inner = (
        '<div style="position:absolute;inset:0;background:linear-gradient(180deg,#14040A 0%,#3A0A14 60%,#5A0F1F 100%)"></div>'
        + '<div style="position:absolute;inset:0;background:radial-gradient(circle,rgba(246,220,200,.5) 0 1px,rgba(0,0,0,0) 2px) 0 0/90px 70px;opacity:.5"></div>'
        + photo('nocturne', 'n06_glow', 0, 0, 1080, 1080, 900, (250, 230),
                extra='-webkit-mask-image:linear-gradient(180deg,transparent 230px,#000 420px);mask-image:linear-gradient(180deg,transparent 230px,#000 420px)')
        + '<div style="position:absolute;inset:0;background:linear-gradient(90deg,#14040A 0%,rgba(20,4,10,.9) 40%,rgba(20,4,10,.1) 68%,rgba(20,4,10,0) 85%)"></div>'
        + '<div style="position:absolute;left:0;right:0;top:0;height:260px;background:linear-gradient(180deg,#14040A 30%,rgba(20,4,10,0))"></div>'
        + '<div style="position:absolute;left:0;right:0;bottom:0;height:230px;background:linear-gradient(0deg,#14040A 35%,rgba(20,4,10,0))"></div>'

        + '<div style="position:absolute;left:64px;top:56px;font-size:13px;letter-spacing:.32em;color:#C9A595">NOCTURNE &amp; CO. · GLOW WINE<span style="letter-spacing:.04em"> · 뱅쇼</span></div>'
        + ('<h1 style="position:absolute;left:58px;top:100px;margin:0;font-family:\'Archivo Black\',sans-serif;font-weight:400;font-size:128px;line-height:.92;color:%s;letter-spacing:-3px">'
           'HOT<br><span style="color:%s">WINE</span><span style="display:block;margin-top:14px;font-size:78px;line-height:.98;letter-spacing:-1px">FOR COLD<br>CITIES.</span></h1>' % (cream, orange))
        + '<div style="position:absolute;left:66px;top:560px;%s;font-weight:700;font-size:26px;color:%s">차가운 도시를 위한 따뜻한 와인.</div>' % (KS, cream)
        + tag
        + ('<div style="position:absolute;left:66px;top:620px;display:flex;gap:10px">%s</div>'
           % ''.join('<span style="border:1px solid rgba(246,220,200,.5);color:%s;border-radius:999px;padding:8px 14px;font-size:15px">%s</span>' % (cream, t)
                     for t in ('ORANGE · 오렌지', 'CINNAMON · 시나몬', 'CLOVE · 정향')))
        + ('<div style="position:absolute;left:66px;top:684px;font-family:\'Archivo Black\',sans-serif;font-size:20px;color:%s">SERVE WARM OR COLD'
           '<span style="%s;font-weight:500;font-size:16px;color:#D8BFB2"> · 따뜻하게도, 차갑게도</span></div>' % (orange, KS))
        + ('<div style="position:absolute;left:66px;right:66px;bottom:58px;display:flex;justify-content:space-between;border-top:1px solid rgba(246,220,200,.25);padding-top:14px;font-size:15px;letter-spacing:.12em;color:#E8D3C6">'
           '<span>SPICED RED WINE</span><span>%s · %s</span><span>%s ABV · %s</span></div>' % (en, ko, LIQUOR['glow']['abv'], LIQUOR['glow']['vol'].upper()))
        + notice(NOTICE_LIQUOR, '#B0928A'))
    return board(inner, '#14040A', '#fff')


def feliz():
    """Party ticket: neon night photo, giant outlined title, confetti, tear-off admission ticket with period + price."""
    en, ko = P('feliz')
    pink, red, ink = '#FF3E8A', '#E1062C', '#1A0710'
    import random as _r
    rnd = _r.Random(3)
    confetti = ''.join('<span style="position:absolute;left:%dpx;top:%dpx;width:%dpx;height:%dpx;background:%s;transform:rotate(%ddeg);opacity:.9"></span>'
                       % (rnd.randrange(0, 1080), rnd.randrange(96, 560), rnd.choice([6, 8, 10]), rnd.choice([14, 18, 22]),
                          rnd.choice([pink, '#FFD23F', '#FFFFFF', red, '#9BE15D']), rnd.randrange(0, 180)) for _ in range(46))
    ticket = ('<div style="position:absolute;left:60px;top:700px;width:600px;height:170px;transform:rotate(-3deg);display:flex;'
              'filter:drop-shadow(0 18px 30px rgba(0,0,0,.45))">'
              '<div style="flex:1;background:#FFF2F7;color:%s;padding:20px 26px;position:relative;'
              '-webkit-mask:radial-gradient(circle 14px at 100%% 50%%,#0000 98%%,#000) ;mask:radial-gradient(circle 14px at 100%% 50%%,#0000 98%%,#000)">'
              '<div style="font-family:\'Archivo Black\',sans-serif;font-size:14px;letter-spacing:.3em;color:%s">ADMIT ONE · 입장권</div>'
              '<div style="margin-top:8px;font-family:\'Abril Fatface\',serif;font-size:40px;line-height:1">%s</div>'
              '<div style="margin-top:6px;%s;font-weight:900;font-size:20px;color:%s">%s · %s</div></div>'
              '<div style="width:180px;background:%s;color:#fff;border-left:3px dashed #FFF2F7;display:flex;flex-direction:column;align-items:center;justify-content:center;'
              '-webkit-mask:radial-gradient(circle 14px at 0 50%%,#0000 98%%,#000);mask:radial-gradient(circle 14px at 0 50%%,#0000 98%%,#000)">'
              '<div style="font-family:Anton,sans-serif;font-size:66px;line-height:1">%s</div>'
              '<div style="font-family:\'Archivo Black\',sans-serif;font-size:20px">BLANCO</div>'
              '<div style="margin-top:4px;%s;font-size:12px;font-weight:700">히비스커스 데킬라</div></div></div>'
              % (ink, red, en.title(), KS, red, ko, 'LATE NIGHT · 늦게까지', red, LIQUOR['feliz']['abv'], KS))
    inner = (
        photo('nocturne', 'n04_feliz', 0, 0, 1080, 1080, 900, (230, 230))
        + '<div style="position:absolute;left:0;right:0;top:0;height:400px;background:linear-gradient(180deg,#1A0710 58%,rgba(26,7,16,0))"></div>'
        + '<div style="position:absolute;inset:0;background:linear-gradient(90deg,#1A0710 0%,rgba(26,7,16,.85) 34%,rgba(26,7,16,.1) 56%,rgba(26,7,16,0) 66%)"></div>'
        + '<div style="position:absolute;inset:0;background:radial-gradient(60% 50% at 75% 40%,rgba(255,62,138,.28),rgba(0,0,0,0))"></div>'
        + '<div style="position:absolute;left:0;right:0;bottom:0;height:260px;background:linear-gradient(0deg,#1A0710 20%,rgba(26,7,16,0))"></div>'
        + confetti
        + '<div style="position:absolute;left:60px;top:58px;font-size:13px;letter-spacing:.32em;color:#FFC9DD">NOCTURNE &amp; CO. · HIBISCUS TEQUILA BLANCO<span style="letter-spacing:.04em"> · 히비스커스 데킬라</span></div>'
        + ('<div style="position:absolute;left:52px;top:96px;font-family:Anton,sans-serif;font-size:250px;line-height:.86;letter-spacing:-2px">'
           '<div style="color:transparent;-webkit-text-stroke:3px #FFF2F7">%s</div><div style="color:%s;text-shadow:0 0 40px rgba(255,62,138,.6)">%s</div></div>'
           % (en.split()[0], pink, en.split()[1]))
        + ('<div style="position:absolute;left:64px;top:548px;width:520px"><div style="font-family:\'Kaushan Script\',cursive;font-size:60px;line-height:1;color:#fff">Feliz Noche</div>'
           '<p style="margin:12px 0 0;font-family:\'Abril Fatface\',serif;font-size:26px;line-height:1.2;color:#FFE3EE">Made for nights that don\'t end early.</p>'
           '<p style="margin:6px 0 0;font-size:18px;color:#FFC9DD">일찍 끝나지 않는 밤을 위해.</p></div>')
        + ticket
        + sticker(890, 120, 150, '#9BE15D', ink, [('SALT', 'font-size:22px'), ('&amp;', 'font-family:\'Abril Fatface\',serif;font-size:26px'), ('LIME', 'font-size:22px'), ('소금과 라임', '%s;font-size:12px;font-weight:700;margin-top:4px' % KS)], rot=12)
        + ('<div style="position:absolute;left:60px;right:60px;bottom:58px;display:flex;justify-content:space-between;border-top:1px solid rgba(255,242,247,.25);padding-top:14px;font-size:15px;letter-spacing:.12em;color:#FFE3EE">'
           '<span>SIP SLOW. PARTY FAST. · 천천히 마시고, 신나게 놀아요.</span><span>%s ABV · %s</span></div>' % (LIQUOR['feliz']['abv'], LIQUOR['feliz']['vol'].upper()))
        + notice(NOTICE_LIQUOR, '#D9A9BC'))
    return board(inner, ink, '#fff')


def stac():
    en, ko = P('stac')
    copper, gold = '#8C4A1C', '#B08D57'
    barcode = ''.join('<span style="display:inline-block;width:%dpx;height:56px;background:#EDE3D2;margin-right:%dpx"></span>' % (w, g)
                      for w, g in [(3, 2), (1, 3), (2, 1), (4, 2), (1, 1), (2, 3), (3, 1), (1, 2), (2, 2), (4, 1), (1, 3), (2, 1), (3, 2), (1, 1), (2, 2), (1, 3), (3, 1)])
    inner = (
        photo('nocturne', 'n07_stac', 0, 0, 1080, 1080, 900, (330, 170))
        + '<div style="position:absolute;inset:0;background:linear-gradient(90deg,rgba(13,11,10,.92) 0%,rgba(13,11,10,.55) 40%,rgba(13,11,10,0) 64%)"></div>'
        + '<div style="position:absolute;left:0;right:0;top:0;height:300px;background:linear-gradient(180deg,#0D0B0A 35%,rgba(13,11,10,0))"></div>'
        + '<div style="position:absolute;left:56px;right:56px;top:40px;display:flex;justify-content:space-between;font-size:13px;letter-spacing:.3em;color:#B9A88E"><span>ISSUE 03 · SIDE B · TRACK B3</span><span>NOCTURNE &amp; CO.</span></div>'
        + ('<h1 style="position:absolute;left:40px;right:40px;top:58px;margin:0;text-align:center;font-family:Cinzel,serif;font-weight:600;font-size:176px;letter-spacing:.02em;line-height:1;'
           'background:linear-gradient(180deg,#F3DDB0 0%%,#C9A46A 50%%,%s 100%%);-webkit-background-clip:text;background-clip:text;color:transparent">STACVORE</h1>' % gold)
        + ('<div style="position:absolute;left:58px;top:300px;width:430px">'
           '<div style="display:inline-block;background:%s;color:#F3E6D0;font-family:Cinzel,serif;font-size:18px;letter-spacing:.24em;padding:8px 14px">%s</div>'
           '<div style="margin-top:12px;%s;font-weight:700;font-size:44px;color:#F3E6D0">%s</div>'
           '<div style="margin-top:34px;font-family:\'Cormorant Garamond\',serif;font-style:italic;font-size:40px;line-height:1.15;color:#EDE3D2">Pick a night. Any night.<br><span style="color:%s">Warm, slow, and deeply smoky.</span></div>'
           '<div style="margin-top:12px;font-size:18px;line-height:1.6;color:#C7B9A4">아무 밤이나 골라 보세요. 따뜻하고, 느리고, 깊게 스모키하게.</div>'
           '<div style="margin-top:34px;border-top:1px solid rgba(237,227,210,.3);padding-top:16px;font-size:15px;letter-spacing:.14em;color:#C7B9A4;line-height:1.9">'
           'ISLAY STYLE · HEAVILY PEATED<br>PEAT · SEA SALT · DARK CHOCOLATE<br><span style="letter-spacing:.04em">피트 · 바다 소금 · 다크 초콜릿</span></div></div>'
           % (copper, en.replace("'", '&#39;'), KS, ko, gold))
        + sticker(856, 262, 184, copper, '#F3E6D0', [('AGED', 'font-family:Cinzel,serif;font-size:18px;letter-spacing:.14em'), ('10', 'font-family:Cinzel,serif;font-size:64px;line-height:1;margin-top:4px'), ('YEARS', 'font-family:Cinzel,serif;font-size:18px;letter-spacing:.14em'), ('10년 숙성', '%s;font-size:13px;font-weight:700;margin-top:6px' % KS)], rot=-8, ring='rgba(243,230,208,.5)')
        + ('<div style="position:absolute;left:58px;bottom:62px;display:flex;align-items:flex-end;gap:18px"><div>%s</div>'
           '<div style="font-size:13px;letter-spacing:.2em;color:#C7B9A4;line-height:1.8">BOURBON CASK · 버번 캐스크<br>%s ABV · %s</div></div>' % (barcode, LIQUOR['stac']['abv'], LIQUOR['stac']['vol'].upper()))
        + notice(NOTICE_LIQUOR, '#9C8E7A'))
    return board(inner, '#0D0B0A', '#EDE3D2')


# ───────────────────────── MUON ─────────────────────────
INK, STONE, COPPER = '#2A2825', '#E7E3DB', '#8C4F2C'
SERIF = "font-family:'Cormorant Garamond',serif"


def still():
    en, ko = 'Make room for warmth.', '온기가 머물 자리를 만들어요'  # owner 2026-12-23: replaces WARM WEEK
    inner = (
        photo('muon', 'm02_still_candle', 0, 0, 1080, 1080, 1080, (0, 0))
        + '<div style="position:absolute;left:0;right:0;top:0;height:420px;background:linear-gradient(180deg,rgba(231,227,219,.92) 30%,rgba(231,227,219,0))"></div>'
        + '<div style="position:absolute;left:0;right:0;bottom:0;height:300px;background:linear-gradient(0deg,rgba(231,227,219,.95) 25%,rgba(231,227,219,0))"></div>'
        + '<div style="position:absolute;left:72px;top:60px;right:72px;display:flex;justify-content:space-between;font-size:13px;letter-spacing:.32em;color:#6E675E"><span>MUON — STILL</span><span>CANDLE<span style="letter-spacing:.04em"> · 캔들</span></span></div>'
        + ('<div style="position:absolute;left:66px;top:96px;%s;font-weight:600;font-size:110px;line-height:.95;color:%s;letter-spacing:-1px">%s</div>'
           % (SERIF, INK, ' '.join(en.split()[:len(en.split())//2]) + '<br><span style="font-style:italic;color:%s">' % COPPER + ' '.join(en.split()[len(en.split())//2:]) + '</span>'))
        + '<div style="position:absolute;left:74px;top:410px;%s;font-size:28px;font-weight:500;color:%s">%s</div>' % (KSER, INK, ko)
        + sticker(780, 150, 210, COPPER, '#F4EFE6', [('45', 'font-family:Inter,sans-serif;font-weight:400;font-size:62px;letter-spacing:-2px'), ('HOURS', SERIF + ';font-size:24px;letter-spacing:.2em;margin-top:2px'), ('200g 소이 왁스', '%s;font-size:13px;margin-top:6px' % KS)],
                  rot=0, font="'Cormorant Garamond',serif", ring='rgba(244,239,230,.45)')
        + ('<div style="position:absolute;left:74px;bottom:110px;width:600px">'
           '<div style="%s;font-weight:300;font-size:64px;line-height:1;color:%s">STILL</div>'
           '<div style="margin-top:8px;%s;font-style:italic;font-size:30px;color:%s">Stillness, scented. <span style="%s;font-style:normal;font-size:18px;color:#6E675E">— 향이 있는 고요함.</span></div></div>'
           % (SERIF, INK, SERIF, INK, KS))
        + ('<div style="position:absolute;right:74px;bottom:112px;text-align:right;font-size:15px;line-height:1.9;letter-spacing:.08em;color:#6E675E">'
           'SOY WAX · COTTON WICK<br>COPPER VESSEL · 구리빛 용기</div>')
        + '<div style="position:absolute;left:74px;right:74px;bottom:58px;border-top:1px solid #B9B0A2;padding-top:12px;display:flex;justify-content:space-between;font-size:14px;letter-spacing:.16em;color:#6E675E"><span>CANDLE · 캔들</span><span>MUON 無溫</span></div>'
        + notice(NOTICE_OTHER, '#8C857A', 18))
    return board(inner, STONE, INK)


def supper():
    """Photo-led like STILL / AFTERGLOW: the set on linen, big serif name, vertical Korean line, piece list."""
    en, ko = P('supper')
    items = MUON_F['supper']['items']
    pieces = ''.join('<div style="display:flex;justify-content:space-between;border-top:1px solid rgba(42,40,37,.25);padding:9px 0">'
                     '<span style="font-size:16px;color:%s">%s</span><span style="font-family:Inter,sans-serif;font-size:14px;color:%s">%s</span></div>'
                     % (INK, n, '#6E675E', d) for n, d, _ in items)
    inner = (
        photo('muon', pick('muon', 'm03_supper_banner'), 0, 0, 1080, 1080, 1120, (120, -40))
        + '<div style="position:absolute;left:0;top:0;bottom:0;width:640px;background:linear-gradient(90deg,rgba(231,227,219,.97) 70%,rgba(231,227,219,0))"></div>'
        + '<div style="position:absolute;left:0;right:0;top:0;height:200px;background:linear-gradient(180deg,rgba(231,227,219,.85),rgba(231,227,219,0))"></div>'
        + '<div style="position:absolute;left:72px;right:72px;top:60px;display:flex;justify-content:space-between;font-size:13px;letter-spacing:.32em;color:#6E675E"><span>MUON — N°02 SLOW SUPPER</span><span>TABLEWARE<span style="letter-spacing:.04em"> · 테이블웨어</span></span></div>'
        + ('<div style="position:absolute;left:66px;top:110px;%s;font-weight:600;font-size:150px;line-height:.86;color:%s;letter-spacing:-3px">Slow<br><i style="color:%s">Supper</i></div>'
           % (SERIF, INK, COPPER))
        + '<div style="position:absolute;left:74px;top:398px;display:inline-flex;gap:10px;align-items:center;border:1px solid %s;color:%s;padding:9px 16px;font-size:15px;letter-spacing:.2em">%s<span style="%s;letter-spacing:0;font-weight:500">· %s</span></div>' % (COPPER, COPPER, en, KS, ko)
        + ('<div style="position:absolute;left:76px;top:480px;width:380px"><div style="%s;font-style:italic;font-size:34px;line-height:1.2;color:%s">Every meal is a warm welcome. Nothing more.</div>'
           '<div style="margin-top:12px;font-size:18px;line-height:1.6;color:#4A4640">모든 식사는 따뜻한 환대예요.<br>그 이상은 필요 없어요.</div></div>' % (SERIF, INK))
        + '<div style="position:absolute;left:52px;top:700px;width:404px;padding:20px 24px;background:rgba(231,227,219,.94);box-shadow:0 10px 30px rgba(42,40,37,.08)"><div style="font-size:13px;letter-spacing:.24em;color:#6E675E;margin-bottom:6px">4 PIECES · 네 가지 그릇</div>%s<div style="border-top:1px solid rgba(42,40,37,.25)"></div></div>' % pieces
        + sticker(846, 760, 170, COPPER, '#F4EFE6', [('HAND', SERIF + ';font-size:20px;letter-spacing:.24em'), ('MADE', SERIF + ';font-size:20px;letter-spacing:.24em'), ('STONEWARE', 'font-family:Inter,sans-serif;font-size:13px;letter-spacing:.14em;margin-top:6px'), ('손으로 빚은 스톤웨어', '%s;font-size:11px;margin-top:4px' % KS)],
                  rot=0, font="'Cormorant Garamond',serif", ring='rgba(244,239,230,.45)')
        + notice(NOTICE_OTHER, '#8C857A', 18))
    return board(inner, STONE, INK)


def glowlamp():
    en, ko = P('glowlamp')
    cream = '#F1E6D3'
    inner = (
        photo('muon', 'm05_afterglow_lamp', 0, 0, 1080, 1080, 1180, (-100, -40))
        + '<div style="position:absolute;inset:0;background:linear-gradient(90deg,rgba(20,17,14,.9) 0%,rgba(20,17,14,.55) 36%,rgba(20,17,14,0) 60%)"></div>'
        + '<div style="position:absolute;left:0;right:0;bottom:0;height:420px;background:linear-gradient(0deg,#14110E 25%,rgba(20,17,14,0))"></div>'
        + '<div style="position:absolute;left:66px;right:66px;top:60px;display:flex;justify-content:space-between;font-size:13px;letter-spacing:.32em;color:#B5A994"><span>MUON — AFTERGLOW</span><span>LIGHT<span style="letter-spacing:.04em"> · 조명</span></span></div>'
        + ('<div style="position:absolute;left:66px;top:118px;display:inline-flex;gap:12px;align-items:center;border:1px solid %s;color:%s;padding:10px 16px;font-size:16px;letter-spacing:.24em">%s'
           '<span style="letter-spacing:0;font-weight:500">· %s</span></div>' % (cream, cream, en, ko))
        + ('<div style="position:absolute;left:66px;top:190px;width:420px;color:%s"><div style="font-size:15px;letter-spacing:.2em;color:#B5A994">WARM WHITE · 2700K</div>'
           '<div style="margin-top:6px;%s;font-size:52px;font-weight:400;line-height:1.05">Light, lowered.</div>'
           '<div style="margin-top:10px;font-size:18px;color:%s">빛은 낮게, 저녁은 길게.</div>'
           '<div style="margin-top:30px;%s;font-style:italic;font-size:32px;line-height:1.2">Just enough light<br>to change everything.</div>'
           '<div style="margin-top:10px;font-size:17px;color:#C9BDA8">모든 걸 바꾸기에 딱 충분한 빛.</div></div>' % (cream, SERIF, '#E7B98A', SERIF))
        + ('<div style="position:absolute;left:40px;right:40px;bottom:130px;text-align:center;%s;font-weight:300;font-size:184px;line-height:.85;letter-spacing:-4px;color:%s">AFTER<span style="font-style:italic;color:#E7B98A">glow</span></div>' % (SERIF, cream))
        + '<div style="position:absolute;left:66px;right:66px;bottom:58px;display:flex;justify-content:space-between;border-top:1px solid rgba(241,230,211,.25);padding-top:12px;font-size:14px;letter-spacing:.16em;color:#B5A994"><span>LIGHT · 조명</span><span>LINEN SHADE · CERAMIC BASE · 리넨 갓 · 도자 받침</span></div>'
        + notice(NOTICE_OTHER, '#8F8574', 18))
    return board(inner, '#14110E', cream)


# ───────────────────────── RANOK ─────────────────────────

def ranok():
    en, ko = P('ranok')
    amber, txt = '#D8C3A0', '#ECE8DF'
    mar = "font-family:'Marcellus',serif"
    inner = (
        photo('ranok', pick('ranok', 'r10_private_pool', 'r00_main_bluehour'), 0, 0, 1080, 1080, 1080, (0, 0))
        + '<div style="position:absolute;left:0;right:0;top:0;height:560px;background:linear-gradient(180deg,rgba(14,26,38,.85) 25%,rgba(14,26,38,0))"></div>'
        + '<div style="position:absolute;left:0;right:0;bottom:0;height:360px;background:linear-gradient(0deg,#0E1A26 20%,rgba(14,26,38,0))"></div>'
        + '<div style="position:absolute;left:64px;right:64px;top:56px;display:flex;justify-content:space-between;align-items:center"><span style="%s;font-size:26px;letter-spacing:.3em;color:%s">RANOK <span style="%s;font-size:14px;letter-spacing:.1em">라녹</span></span>'
          '<span style="font-size:13px;letter-spacing:.3em;color:#9AA5AA">OCEAN VIEW STAY<span style="letter-spacing:.04em"> · 바다 앞 숙소</span></span></div>' % (mar, txt, KSER)
        + ('<div style="position:absolute;left:0;right:0;top:150px;text-align:center"><div style="%s;font-size:112px;line-height:.95;color:%s;letter-spacing:.02em">%s</div>'
           '<div style="margin-top:16px;%s;font-size:30px;color:%s">%s</div></div>' % (mar, txt, 'PRIVATE POOL<br>VILLA', KSER, amber, ko))
        + ('<div style="position:absolute;left:0;right:0;top:470px;display:flex;justify-content:center">'
           '<div style="display:inline-flex;align-items:center;gap:18px;background:%s;color:#0E1A26;padding:14px 28px;border-radius:999px">'
           '<span style="%s;font-size:24px">Private Pool</span><span style="width:1px;height:24px;background:#0E1A26;opacity:.4"></span>'
           '<span style="font-size:18px;font-weight:700">사계절 온수풀 · 오션뷰 자쿠지 · 통창 욕조</span></div></div>' % (amber, mar))
        + ('<div style="position:absolute;left:64px;right:64px;bottom:110px;display:flex;justify-content:space-between;align-items:flex-end">'
           '<div><p style="margin:0;%s;font-size:34px;line-height:1.25;color:%s">Sea air. Open horizon.<br>Rolling waves. Nowhere to be.</p>'
           '<p style="margin:10px 0 0;%s;font-size:17px;color:#9AA5AA">바다향. 탁 트인 수평선. 일렁이는 파도. 서둘러 갈 곳은 없어요.</p></div>'
           '<div style="text-align:right"><div style="font-size:14px;letter-spacing:.18em;color:#9AA5AA">%s</div>'
           '<div style="margin-top:12px;display:inline-block;border:1px solid %s;color:%s;padding:14px 26px;%s;font-size:18px">예약하기 →</div></div></div>'
           % (mar, txt, KSER, 'JEJU · SEOGWIPO · 독채 3동', txt, txt, KSER))
        + '<div style="position:absolute;left:64px;right:64px;bottom:58px;border-top:1px solid rgba(236,232,223,.2);padding-top:12px;display:flex;justify-content:space-between;font-size:13px;letter-spacing:.16em;color:#9AA5AA"><span>체크인 16:00 · 체크아웃 11:00</span><span>HORIZON · TIDE · SALT</span></div>'
        + notice(NOTICE_OTHER, '#7F8A8F', 18))
    return board(inner, '#0E1A26', txt)


BANNERS = [
    ('nocturne', 'Promo_RedNoelGin', '홍보 배너 · RED NOEL GIN', gin, '#070607'),
    ('nocturne', 'Promo_MidnightFizz', '홍보 배너 · MIDNIGHT FIZZ', fizz, '#0B0B0C'),
    ('nocturne', 'Promo_SnowRiot', '홍보 배너 · SNOW RIOT', snow, '#F4F1EA'),
    ('nocturne', 'Promo_GlowWine', '홍보 배너 · GLOW WINE', glow, '#14040A'),
    ('nocturne', 'Promo_FelizNoche', '홍보 배너 · FELIZ NOCHE', feliz, '#1A0710'),
    ('nocturne', 'Promo_Stacvore', '홍보 배너 · STACVORE', stac, '#0D0B0A'),
    ('muon', 'Promo_Still', '홍보 배너 · STILL', still, STONE),
    ('muon', 'Promo_SlowSupper', '홍보 배너 · SLOW SUPPER', supper, STONE),
    ('muon', 'Promo_Afterglow', '홍보 배너 · AFTERGLOW', glowlamp, '#14110E'),
    ('ranok', 'Promo_Ranok', '홍보 배너 · RANOK', ranok, '#0E1A26'),
]


REPLACES = {  # promo banner -> the banner board it replaces (same canvas slot)
    'Promo_RedNoelGin.dc.html': 'Banner_RedNoelGin.dc.html', 'Promo_MidnightFizz.dc.html': 'Banner_MidnightFizz.dc.html',
    'Promo_SnowRiot.dc.html': 'Banner_SnowRiot.dc.html', 'Promo_GlowWine.dc.html': 'Banner_GlowWine.dc.html',
    'Promo_FelizNoche.dc.html': 'Banner_FelizNoche.dc.html', 'Promo_Stacvore.dc.html': 'Banner_Stacvore.dc.html',
    'Promo_Still.dc.html': 'Banner_Still.dc.html', 'Promo_SlowSupper.dc.html': 'Banner_SlowSupper.dc.html',
    'Promo_Afterglow.dc.html': 'Banner_Afterglow.dc.html', 'Promo_Ranok.dc.html': 'Main.dc.html',
}


def add_to_canvas(brand, entries):
    """Each promo banner takes the canvas slot (position and order) of the banner it replaces; the old board is removed."""
    path = os.path.join(ROOT, 'canvases', brand, 'canvas.json')
    cj = json.load(open(path, encoding='utf-8'))
    boards, order = cj['boards'], cj['order']
    for fn, title in entries:
        old = REPLACES[fn]
        slot = boards.pop(old, None) or boards.get(fn)
        boards[fn] = {'x': slot['x'], 'y': slot['y'], 'w': 1080, 'h': 1080, 'title': title}
        if old in order:
            order[order.index(old)] = fn
        elif fn not in order:
            order.insert(0, fn)
        for d in ('canvases', 'preview', os.path.join('exports', 'B')):
            ext = '.dc.html' if d == 'canvases' else ('.html' if d == 'preview' else '.jpg')
            p = os.path.join(ROOT, d, brand, old.replace('.dc.html', ext))
            if os.path.exists(p):
                os.remove(p)
    cj.get('notes', {}).pop('t_promo', None)
    # boards dict in canvas order
    cj['boards'] = {k: boards[k] for k in order if k in boards}
    cj['boards'].update({k: v for k, v in boards.items() if k not in cj['boards']})
    with open(path, 'w', encoding='utf-8') as fh:
        fh.write(json.dumps(cj, ensure_ascii=False, separators=(',', ':')).replace('},"', '},\n"'))


def main():
    per = {}
    for brand, fn, title, make, bg in BANNERS:
        with open(os.path.join(ROOT, 'canvases', brand, fn + '.dc.html'), 'w', encoding='utf-8') as fh:
            fh.write(page(title, make(), bg))
        per.setdefault(brand, []).append((fn + '.dc.html', title))
    for brand, entries in per.items():
        add_to_canvas(brand, entries)
    print('wrote %d promo banners' % len(BANNERS))


if __name__ == '__main__':
    main()
