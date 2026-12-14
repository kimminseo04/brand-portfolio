import os
import sys as _sys
_sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'common'))
from photo import grain_css, with_photo, find_photo, desktop1920, DESKTOP_W  # noqa: E402
from facts import RANOK as RF  # noqa: E402  (Jeju ocean-view private pool villas, owner 2026-12-10)


def pick(*names):
    """First RANOK photo that exists: new villa interiors from GPT first, current photos as fallback."""
    for n in names:
        if find_photo('ranok', n):
            return n
    return names[-1]


# villa spaces (replace the four time-of-day photos): new shot name, fallback, label, copy
SPACES = [
    ('r10_private_pool', 'r00_main_bluehour', 'PRIVATE POOL', '프라이빗 온수풀', '사계절 데워 둔 물, 수평선과 높이를 맞춘 풀.'),
    ('r11_jacuzzi', 'r05_horizon_room', 'JACUZZI', '오션뷰 자쿠지', '따뜻한 물에 몸을 담그고 바다만 바라보는 시간.'),
    ('r12_bathtub', 'r06_tide_suite', 'BATH', '통창 욕조', '욕조 너머로 파도가 보이는 바스룸.'),
    ('r13_bedroom', 'r07_salt_house', 'BEDROOM', '침실', '눈을 뜨면 가장 먼저 바다가 보이는 침대.'),
]
TIME_PHOTO = ['r01_0600_sunrise', 'r02_1000_terrace', 'r03_1700_bluehour', 'r04_2200_night']
ROOM_PHOTO = ['r05_horizon_room', 'r06_tide_suite', 'r07_salt_house']
import json
import shutil
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rscenes import sea_scene, horizon_scene, room_scene, local_map, ic  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, '..', '..', 'canvases', 'ranok')

BG = '#0A0F12'
TXT = '#ECE8DF'
MUTE = '#9AA5AA'
HAIR = '#2A363C'
AMB = '#E7B070'
CREAM = '#F1EDE4'
CINK = '#1A1F22'
CMUTE = '#5C625F'
CHAIR = '#CFC8BA'
MAR = "font-family: 'Marcellus', 'Noto Serif KR', serif"
KS = "font-family: 'Noto Serif KR', serif"
FONTS = ('<link href="https://fonts.googleapis.com/css2?family=Marcellus&amp;family=Cormorant+Garamond:ital,wght@1,500&amp;family=Noto+Serif+KR:wght@300;400;500'
         '&amp;display=swap" rel="stylesheet">')
EMPTY_SCRIPT = 'class Component extends DCLogic { renderVals() { return {}; } }'


def page(title, w, h, root, css='', script=EMPTY_SCRIPT):
    return ('<!doctype html>\n<html lang="ko">\n<head>\n<meta charset="utf-8">\n<title>%s</title>\n'
            '<script src="./support.js"></script>\n</head>\n<body>\n<x-dc>\n<helmet>\n%s\n<style>\nbody{margin:0;background:%s;word-break:keep-all}\nh1,h2,h3{text-wrap:balance}\np,span{text-wrap:pretty}\n%s</style>\n</helmet>\n'
            '%s\n</x-dc>\n<script type="text/x-dc" data-dc-script data-props=\'{"$preview":{"width":%d,"height":%d}}\'>\n%s\n</script>\n</body>\n</html>\n'
            % (title, FONTS, BG, grain_css(.1) + css, root, w, h, script))


def write(name, text):
    with open(os.path.join(OUT, name), 'w') as f:
        f.write(text)


def logo(size=24, color=TXT, sub=MUTE):
    return ('<span style="display: inline-flex; align-items: baseline; gap: 14px"><span style="%s; font-size: %dpx; letter-spacing: 0.32em; color: %s">RANOK</span>'
            '<span style="%s; font-size: 12px; letter-spacing: 0.3em; color: %s">라녹</span></span>' % (MAR, size, color, KS, sub))


def topbar(right, top=64):
    return ('<div style="position: absolute; left: 96px; right: 96px; top: %dpx; display: flex; justify-content: space-between; align-items: center">%s'
            '<span style="%s; font-size: 13px; letter-spacing: 0.3em; color: %s">%s</span></div>' % (top, logo(), MAR, MUTE, right))


def svg_fixed(sc, w, h, label=None):
    return sc.svg('display:block;width:%dpx;height:%dpx' % (w, h), label=label)


def chev(side, x, y, color='#ECE8DF', size=40):
    return ('<div style="position: absolute; left: %dpx; top: %dpx; color: %s">%s</div>' % (x, y, color, ic(side, size, color, 1)))


def dots(n, active, color=TXT, dim='#3A474D'):
    return ''.join('<span style="width: 6px; height: 6px; border-radius: 50%%; background: %s"></span>' % (color if k == active else dim) for k in range(n))


# =====================================================================
def banner():
    sc = with_photo(sea_scene(888, 560, 2, hz=.56, right=.44, seed=1), 'ranok', 'r03_1700_bluehour')
    root = '''<div style="position: relative; width: 1080px; height: 1080px; overflow: hidden; background: %(bg)s; color: %(txt)s">
  %(top)s
  <div style="position: absolute; left: 96px; top: 140px; width: 888px; height: 560px">%(svg)s</div>
  %(cl)s%(cr)s
  <div style="position: absolute; left: 0; right: 0; top: 724px; display: flex; justify-content: center; gap: 10px">%(dots)s</div>
  <div style="position: absolute; left: 96px; right: 96px; top: 770px; display: flex; flex-direction: column; align-items: center; gap: 22px; text-align: center">
    <h1 style="margin: 0; %(mar)s; font-weight: 400; font-size: 46px; line-height: 1.32; letter-spacing: 0.01em">Sea air. Open horizon.<br>Rolling waves. Nowhere to be.</h1>
    <p style="margin: 0; %(ks)s; font-weight: 300; font-size: 19px; color: %(mute)s">바다향. 탁 트인 수평선. 일렁이는 파도. 서둘러 갈 곳은 없어요.</p>
  </div>
  <div style="position: absolute; left: 0; right: 0; top: 1000px; text-align: center; %(mar)s; font-size: 13px; letter-spacing: 0.34em; color: %(amb)s">06:00 — 22:00</div>
</div>''' % dict(bg=BG, txt=TXT, mute=MUTE, amb=AMB, mar=MAR, ks=KS, top=topbar('OCEAN VIEW STAY'),
                svg=svg_fixed(sc, 888, 560, '바다 앞 라녹 건물의 블루아워 풍경'), dots=dots(4, 2),
                cl=chev('left', 34, 400), cr=chev('right', 1006, 400))
    write('Main.dc.html', page('RANOK 배너', 1080, 1080, root))


def card_1():
    sc = with_photo(sea_scene(888, 640, 0, hz=.58, right=.42, seed=2), 'ranok', 'r01_0600_sunrise')
    root = '''<div style="position: relative; width: 1080px; height: 1350px; overflow: hidden; background: %(bg)s; color: %(txt)s">
  %(top)s
  <div style="position: absolute; left: 96px; top: 140px; width: 888px; height: 640px">%(svg)s</div>
  <div style="position: absolute; left: 96px; right: 96px; top: 836px; display: flex; flex-direction: column; align-items: center; gap: 22px; text-align: center">
    <p style="margin: 0; %(ks)s; font-weight: 300; font-size: 22px; color: %(mute)s">바다 앞 숙소에서</p>
    <h1 style="margin: 0; %(ks)s; font-weight: 300; font-size: 76px; line-height: 1.3; letter-spacing: -0.01em">아무것도<br>안 하는 법</h1>
    <span style="%(mar)s; font-size: 18px; letter-spacing: 0.42em; color: %(amb)s; margin-top: 6px">FIVE WAYS<span style="letter-spacing: 0.04em"> · 다섯 가지</span></span>
  </div>
  <span style="position: absolute; left: 0; right: 0; top: 1252px; text-align: center; %(ks)s; font-size: 15px; color: %(mute)s">옆으로 넘겨보세요 →</span>
</div>''' % dict(bg=BG, txt=TXT, mute=MUTE, amb=AMB, mar=MAR, ks=KS, top=topbar('01 / 03'),
                svg=svg_fixed(sc, 888, 640, '해 뜨는 바다와 라녹'))
    write('Card_01.dc.html', page('RANOK 카드뉴스 1 표지', 1080, 1350, root))


def card_2():
    sc = with_photo(horizon_scene(888, 240, 3, hz=.52, seed=3, sun=(.5, .3)), 'ranok', 'r09_waves', '50% 40%')
    ways = [
        ('알람을 끄고, 파도에 눈뜨기', '커튼 사이로 들어오는 첫 빛이 알람입니다.'),
        ('커피는 천천히 내리기', '김이 피어오르는 걸 끝까지 바라봅니다.'),
        ('테라스에서 맨발로 서기', '소금기 머금은 바람이 하루의 속도를 정합니다.'),
        ('수평선만 보며 멍하니', '할 일 목록은 객실 밖에 두고 들어옵니다.'),
        ('블루아워에 불 켜지 않기', '해 진 뒤 푸른 시간을 그대로 두세요.'),
    ]
    rows = ''
    for k, (t, d) in enumerate(ways):
        last = ' border-bottom: 1px solid %s;' % HAIR if k == 4 else ''
        rows += '''<div style="display: flex; gap: 36px; align-items: baseline; padding: 28px 0; border-top: 1px solid %(hair)s;%(last)s">
      <span style="%(mar)s; font-size: 22px; letter-spacing: 0.1em; color: %(amb)s; width: 50px; flex: none">0%(n)d</span>
      <div style="display: flex; flex-direction: column; gap: 8px"><span style="%(ks)s; font-weight: 400; font-size: 32px">%(t)s</span><span style="%(ks)s; font-weight: 300; font-size: 18px; color: %(mute)s">%(d)s</span></div>
    </div>
    ''' % dict(hair=HAIR, last=last, mar=MAR, ks=KS, amb=AMB, mute=MUTE, n=k + 1, t=t, d=d)
    root = '''<div style="position: relative; width: 1080px; height: 1350px; overflow: hidden; background: %(bg)s; color: %(txt)s">
  %(top)s
  <div style="position: absolute; left: 96px; top: 140px; width: 888px; height: 240px">%(svg)s</div>
  <div style="position: absolute; left: 96px; right: 96px; top: 428px; display: flex; flex-direction: column">
    %(rows)s</div>
  <span style="position: absolute; left: 0; right: 0; top: 1252px; text-align: center; %(ks)s; font-size: 15px; color: %(mute)s">다음 장 →</span>
</div>''' % dict(bg=BG, txt=TXT, mute=MUTE, ks=KS, top=topbar('02 / 03'), rows=rows, svg=svg_fixed(sc, 888, 240))
    write('Card_02.dc.html', page('RANOK 카드뉴스 2 다섯 가지 방법', 1080, 1350, root))


def card_3():
    sc = with_photo(sea_scene(1080, 1350, 3, hz=.6, right=.5, seed=4, vig=.55, sun=(.8, .42)), 'ranok', 'r04_2200_night', '8% 50%')
    root = '''<div style="position: relative; width: 1080px; height: 1350px; overflow: hidden; background: %(bg)s; color: %(txt)s">
  <div style="position: absolute; left: 0; top: 0; width: 1080px; height: 1350px">%(svg)s</div>
  %(top)s
  <div style="position: absolute; left: 96px; right: 96px; top: 196px; display: flex; flex-direction: column; align-items: center; gap: 26px; text-align: center">
    <h2 style="margin: 0; %(mar)s; font-weight: 400; font-size: 76px; line-height: 1.2">Let your days<br>flow with the sea.</h2>
    <p style="margin: 0; %(ks)s; font-weight: 300; font-size: 22px; color: #C9D0D3">당신의 하루가 바다와 함께 흐르도록.</p>
  </div>
  <span style="position: absolute; left: 0; right: 0; top: 1252px; text-align: center; %(mar)s; font-size: 13px; letter-spacing: 0.34em; color: %(mute)s">RANOK · 아침이라는 뜻</span>
</div>''' % dict(bg=BG, txt=TXT, mute=MUTE, mar=MAR, ks=KS, top=topbar('03 / 03'),
                svg=svg_fixed(sc, 1080, 1350, '밤바다와 불 켜진 라녹'))
    write('Card_03.dc.html', page('RANOK 카드뉴스 3 마무리', 1080, 1350, root))


# =====================================================================
INFO = [
    ('building', '객실', '독채 3동 · Horizon · Tide · Salt'),
    ('person', '객실 정원', '기준 2–4명 · 최대 6명'),
    ('clock', '체크인 · 체크아웃', '%s · %s' % (RF['checkin'], RF['checkout'])),
    ('dining', '조식', RF['breakfast']),
    ('wave', '전망', '전 객실 오션뷰'),
    ('paw', '반려동물', '불가'),
    ('wave', '풀 · 자쿠지', RF['pool']),
]


def info_items():
    out = ''
    for name, lab, val in INFO:
        out += ('<div style="display: flex; flex-direction: column; gap: 10px">%s<span style="%s; font-size: 13px; color: %s">%s</span>'
                '<span style="%s; font-size: 17px; color: %s">%s</span></div>' % (ic(name, 30, CINK, 1.1), KS, CMUTE, lab, KS, CINK, val))
    return out


def detail():
    hero = with_photo(sea_scene(740, 540, 2, hz=.6, right=.56, seed=5), 'ranok', pick('r14_exterior_aerial', 'r03_1700_bluehour'))
    day = [
        (0, '06:00', '일출', '커튼을 열면 수평선 위로 첫 빛이 올라옵니다.'),
        (1, '10:00', '테라스 브런치', '바닷바람을 맞으며 천천히 먹는 늦은 아침.'),
        (2, '17:00', '블루아워', '해가 지고 난 직후, 하늘과 바다가 같은 색이 되는 시간.'),
        (3, '22:00', '파도 소리', '불을 끄고 누우면 들리는 건 파도뿐입니다.'),
    ]
    days = ''
    day = [(i, lab, ko, de) for i, (_, _, lab, ko, de) in enumerate(SPACES)]
    for t, tm, ti, de in day:
        sc = with_photo(sea_scene(740, 400, t, hz=.56, right=.44, seed=6 + t), 'ranok', pick(SPACES[t][0], SPACES[t][1]))
        days += '''<div style="display: flex; flex-direction: column; gap: 22px">
      %(svg)s
      <div style="display: flex; gap: 28px; align-items: baseline"><span style="%(mar)s; font-size: 20px; letter-spacing: 0.12em; color: %(txt)s; width: 168px; flex: none">%(tm)s</span>
        <div style="display: flex; flex-direction: column; gap: 6px"><span style="%(ks)s; font-weight: 400; font-size: 22px">%(ti)s</span><span style="%(ks)s; font-weight: 300; font-size: 16px; line-height: 1.7; color: %(mute)s">%(de)s</span></div></div>
    </div>
    ''' % dict(svg=sc.svg('display:block;width:100%;height:auto', label='%s %s 바다 풍경' % (tm, ti)), mar=MAR, ks=KS, txt=TXT, mute=MUTE, tm=tm, ti=ti, de=de)
    rooms = [
        (i, t, rm['name'], '%s · %s · %s' % (rm['cap'], rm['size'], rm['price']), rm['feat'] + '.')
        for i, (t, rm) in enumerate(zip((2, 0, 3), RF['rooms']))
    ]
    rms = ''
    for v, t, nm, spec, de in rooms:
        sc = with_photo(room_scene(740, 380, t, v, seed=11 + v), 'ranok', pick(('r22_villa_horizon', 'r23_villa_tide', 'r24_villa_salt')[v], ROOM_PHOTO[v]))
        rms += '''<div style="display: flex; flex-direction: column; gap: 18px">
      %(svg)s
      <div style="display: flex; justify-content: space-between; align-items: flex-end; gap: 20px">
        <div style="display: flex; flex-direction: column; gap: 8px"><span style="%(mar)s; font-size: 30px">%(nm)s</span><span style="%(ks)s; font-weight: 300; font-size: 15px; color: %(mute)s">%(de)s %(spec)s</span></div>
        <a href="#info" style="%(ks)s; font-size: 14px; white-space: nowrap">자세히 보기 →</a>
      </div>
    </div>
    ''' % dict(svg=sc.svg('display:block;width:100%;height:auto', label='%s 객실 장면' % nm), mar=MAR, ks=KS, mute=MUTE, nm=nm, de=de, spec=spec)
    closing = with_photo(horizon_scene(860, 700, 3, hz=.62, seed=12, vig=.55, sun=(.5, .5)), 'ranok', 'r09_waves')

    root = '''<div style="width: 860px; min-height: 100vh; box-sizing: border-box; background: %(bg)s; color: %(txt)s; %(ks)s">

  <div style="display: flex; justify-content: space-between; align-items: center; padding: 30px 60px; border-bottom: 1px solid %(hair)s">
    %(logo)s<span style="%(mar)s; font-size: 12px; letter-spacing: 0.3em; color: %(mute)s">OCEAN VIEW STAY</span>
  </div>

  <div style="padding: 60px 60px 0">%(hero)s</div>
  <div style="padding: 70px 60px 0; display: flex; flex-direction: column; align-items: center; gap: 22px; text-align: center">
    <h1 style="margin: 0; %(mar)s; font-weight: 400; font-size: 36px; line-height: 1.45">Sea air. Open horizon.<br>Rolling waves. Nowhere to be.</h1>
    <p style="margin: 0; font-weight: 300; font-size: 17px; line-height: 1.9; color: %(mute)s">바다향. 탁 트인 수평선. 일렁이는 파도. 서둘러 갈 곳은 없어요.</p>
  </div>

  <div style="padding: 130px 60px 0; display: flex; flex-direction: column; align-items: center; gap: 26px; text-align: center">
    <span style="%(mar)s; font-size: 13px; letter-spacing: 0.3em; color: %(amb)s">01 — RANOK</span>
    <h2 style="margin: 0; font-weight: 300; font-size: 32px; line-height: 1.55">'아침'이라는 뜻.<br>바다 위로 해가 뜨는 순간을 위해 지은 집.</h2>
    <p style="margin: 0; max-width: 560px; font-weight: 300; font-size: 17px; line-height: 1.9; color: %(mute)s">노출 콘크리트와 우드, 통창 하나.<br>꾸밈은 덜어내고, 빛과 바다가 인테리어를 대신합니다.</p>
  </div>

  <div style="padding: 130px 60px 0; display: flex; flex-direction: column; gap: 56px">
    <div style="display: flex; flex-direction: column; align-items: center; gap: 14px; text-align: center">
      <span style="%(mar)s; font-size: 13px; letter-spacing: 0.3em; color: %(amb)s">02 — INSIDE THE VILLA</span>
      <h2 style="margin: 0; font-weight: 300; font-size: 30px">바다를 들인 네 개의 공간</h2>
    </div>
    %(days)s
  </div>

  <div style="padding: 140px 60px 0; display: flex; flex-direction: column; gap: 56px">
    <div style="display: flex; flex-direction: column; align-items: center; gap: 18px; text-align: center">
      <span style="%(mar)s; font-size: 13px; letter-spacing: 0.3em; color: %(amb)s">03</span>
      <h2 style="margin: 0; %(mar)s; font-weight: 400; font-size: 34px; letter-spacing: 0.16em">ROOMS</h2>
      <p style="margin: 0; font-weight: 300; font-size: 17px; line-height: 1.8; color: %(mute)s">모든 객실에서 수평선이 보입니다.<br>방마다 다른 방식으로 바다를 들입니다.</p>
    </div>
    %(rooms)s
  </div>

  <div id="info" style="margin-top: 140px; padding: 110px 60px; background: %(cream)s; color: %(cink)s; display: flex; flex-direction: column; gap: 44px">
    <div style="display: flex; flex-direction: column; align-items: center; gap: 12px; text-align: center">
      <span style="%(mar)s; font-size: 12px; letter-spacing: 0.3em; color: %(cmute)s">INFORMATION</span>
      <h2 style="margin: 0; font-weight: 400; font-size: 30px">숙소 정보</h2>
    </div>
    <div style="border-top: 1px solid %(chair)s; padding-top: 44px; display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 40px 32px">
      %(info)s
    </div>
    <p style="margin: 0; font-size: 13px; font-weight: 300; line-height: 1.7; color: %(cmute)s">※ 포트폴리오용 가상 브랜드입니다. 정보는 비슷한 실제 숙소를 참고했습니다.</p>
  </div>

  <div style="position: relative">
    %(closing)s
    <div style="position: absolute; left: 60px; right: 60px; top: 110px; display: flex; flex-direction: column; align-items: center; gap: 22px; text-align: center">
      <h2 style="margin: 0; font-family: 'Cormorant Garamond', serif; font-style: italic; font-weight: 500; font-size: 60px; line-height: 1.12; letter-spacing: 0.01em">Let your days<br>flow with the sea.</h2>
      <p style="margin: 0; %(ks)s; font-weight: 300; font-size: 19px; color: #DDE2E3">당신의 하루가 바다와 함께 흐르도록.</p>
    </div>
  </div>
</div>''' % dict(bg=BG, txt=TXT, mute=MUTE, hair=HAIR, amb=AMB, cream=CREAM, cink=CINK, cmute=CMUTE, chair=CHAIR,
                mar=MAR, ks=KS, logo=logo(20),
                hero=hero.svg('display:block;width:100%;height:auto', label='블루아워의 라녹 외관'),
                days=days, rooms=rms, info=info_items(),
                closing=closing.svg('display:block;width:100%;height:auto'))
    css = 'a{color:%s;text-decoration:none}a:hover{color:%s}\n' % (TXT, AMB)
    write('Detail_Ranok.dc.html', page('RANOK 상세페이지', 860, 7600, root, css))


# =====================================================================
# Landing = a stay homepage (refs: Stayfolio stay pages, stay1meter.imweb.me SPACE page): hero, about,
# a space-by-space photo gallery, villa details, amenities, house rules, location, reservation.
# gallery: (new photo name, fallbacks..., EN label, KO label, caption). New names are requested from GPT
# (docs/briefs/gpt-photo-requests.md); until they arrive the closest existing photo stands in.
GALLERY = [
    (('r14_exterior_aerial', 'r00_main_bluehour'), 'EXTERIOR', '외관 전경', '현무암 돌담 안에 낮게 앉은 독채 세 동, 그 앞은 바로 바다.'),
    (('r15_entrance_stonewall', 'r02_1000_terrace'), 'ENTRANCE', '돌담 입구', '돌담 사이 좁은 길을 지나면 시야가 한 번에 열립니다.'),
    (('r16_living_poolview', 'r05_horizon_room'), 'LIVING', '거실', '몇 계단 내려앉은 거실. 앉으면 풀과 바다의 수면이 이어집니다.'),
    (('r17_kitchen_dining', 'r08_brunch'), 'KITCHEN · DINING', '주방 · 다이닝', '서서 요리하면 바다가 보이는 높이의 아일랜드 주방.'),
    (('r13_bedroom', 'r07_salt_house'), 'BEDROOM 1', '침실 1 · 바다', '눈을 뜨면 가장 먼저 바다가 보이는 침대.'),
    (('r18_bedroom_garden', 'r06_tide_suite'), 'BEDROOM 2', '침실 2 · 정원', '세 면의 창으로 귤밭과 오름이 들어오는 방.'),
    (('r12_bathtub', 'r06_tide_suite'), 'BATH', '통창 욕조', '욕조 너머로 파도가 보이는 바스룸.'),
    (('r11_jacuzzi', 'r05_horizon_room'), 'JACUZZI', '노천 자쿠지', '돌담으로 둘러싼 노천탕. 지붕 대신 하늘.'),
    (('r10_private_pool', 'r01_0600_sunrise'), 'PRIVATE POOL', '프라이빗 온수풀', '사계절 데워 둔 물, 수평선과 높이를 맞춘 풀.'),
    (('r19_rooftop_sunset', 'r03_1700_bluehour'), 'ROOFTOP', '루프탑 데크', '원형 계단을 오르면 노을이 지는 수평선.'),
    (('r20_garden_bbq', 'r07_salt_house'), 'GARDEN · BBQ', '정원 · 바비큐 마당', '올리브나무 아래 화로와 긴 테이블.'),
    (('r21_night_exterior', 'r04_2200_night'), 'NIGHT', '밤의 라녹', '불을 낮추면 파도 소리만 남습니다.'),
]
VILLA_PHOTO = [('r22_villa_horizon', 'r05_horizon_room'), ('r23_villa_tide', 'r06_tide_suite'), ('r24_villa_salt', 'r07_salt_house')]
VILLA_PARTS = [
    ['침실 1 (킹)', '거실 겸 다이닝', '욕실 1 · 통창 욕조', '오션뷰 노천 자쿠지', '테라스'],
    ['침실 2 (퀸 2)', '거실 · 아일랜드 주방', '욕실 2', '야외 온수 풀', '노천탕', '루프탑 데크'],
    ['본채 침실 2 · 별채 침실 1', '거실 · 다이닝 · 주방', '욕실 3', '온수 풀', '노천탕', '바비큐 마당 · 화로'],
]
AMENITY = [
    ('wave', '사계절 온수 풀', '연중 운영, 수온 약 30°C'),
    ('wave', '노천 자쿠지', '무료 · 입실 2일 전 신청'),
    ('dining', '브런치 바구니', '무료 · 체크인 2일 전 신청'),
    ('dining', '주방', '인덕션 · 오븐 · 식기 일체'),
    ('building', '바비큐 · 화로', 'Salt House 마당'),
    ('car', '전용 주차', '독채별 1–2대'),
]
RULES = [
    ('체크인 · 체크아웃', '%s · %s' % (RF['checkin'], RF['checkout'])),
    ('기준 · 최대 인원', '객실별 상이 (객실 안내 참고) · 영유아 포함'),
    ('수영장 · 자쿠지', '풀은 07:00–22:00 · 자쿠지는 입실 2일 전 신청'),
    ('브런치', RF['breakfast']),
    ('반려동물', '동반 불가'),
    ('흡연', '전 구역 금연 (실외 포함)'),
]


def gallery_items():
    out = []
    for names, en, ko, cap in GALLERY:
        nm = pick(*names)
        out.append(dict(en=en, ko=ko, cap=cap, url=find_photo('ranok', nm) or '', real=nm == names[0]))
    return out


def villa_items():
    out = []
    for rm, ph, parts in zip(RF['rooms'], VILLA_PHOTO, VILLA_PARTS):
        out.append(dict(name=rm['name'], cap=rm['cap'], desc=rm['desc'], rate=rm['rate'], max=rm['max'], feat=rm['feat'],
                        size=rm['size'], price=rm['price'], url=find_photo('ranok', pick(*ph)) or '', parts=parts))
    return out


LANDING_SCRIPT = r"""class Component extends DCLogic {
  constructor(props) {
    super(props);
    this.state = { sp: 0, room: 0, nights: 1, guests: 2, booked: false };
  }
  renderVals() {
    const s = this.state;
    const spaces = __SPACES__;
    const rooms = __ROOMS__;
    const on = '#ECE8DF', off = 'transparent', line = '#3A474D', dark = '#0A0F12';
    const n = spaces.length;
    return {
      sp: spaces[s.sp],
      spNo: String(s.sp + 1).padStart(2, '0') + ' / ' + String(n).padStart(2, '0'),
      spaces: spaces.map((t, i) => ({
        ko: t.ko, url: t.url,
        ring: i === s.sp ? on : 'transparent',
        dim: i === s.sp ? 1 : 0.55,
        pick: () => this.setState({ sp: i })
      })),
      spPrev: () => this.setState({ sp: (s.sp + n - 1) % n }),
      spNext: () => this.setState({ sp: (s.sp + 1) % n }),
      rooms: rooms.map((r, i) => ({
        name: r.name, cap: r.cap, url: r.url, feat: r.feat, size: r.size, price: r.price,
        parts: r.parts.join(' · '),
        border: i === s.room ? on : line,
        bg: i === s.room ? on : off,
        fg: i === s.room ? dark : on,
        pick: () => this.setState({ room: i, guests: Math.min(s.guests, r.max), booked: false })
      })),
      roomName: rooms[s.room].name,
      roomCap: rooms[s.room].cap,
      priceText: (rooms[s.room].rate * s.nights).toLocaleString('ko-KR') + '원',
      nights: s.nights,
      guests: s.guests,
      nightsUp: () => this.setState({ nights: Math.min(14, s.nights + 1), booked: false }),
      nightsDown: () => this.setState({ nights: Math.max(1, s.nights - 1), booked: false }),
      guestsUp: () => this.setState({ guests: Math.min(rooms[s.room].max, s.guests + 1), booked: false }),
      guestsDown: () => this.setState({ guests: Math.max(1, s.guests - 1), booked: false }),
      book: () => this.setState({ booked: true }),
      booked: s.booked,
      notBooked: !s.booked
    };
  }
}"""


def landing_defaults(spaces, rooms):
    """The default state's renderVals, for tools/preview.py (static preview of the landing)."""
    on, off, line, dark = '#ECE8DF', 'transparent', '#3A474D', '#0A0F12'
    d = dict(sp=spaces[0], spNo='01 / %02d' % len(spaces),
             spaces=[dict(ko=t['ko'], url=t['url'], ring=on if i == 0 else 'transparent', dim=1 if i == 0 else .55) for i, t in enumerate(spaces)],
             rooms=[dict(name=r['name'], cap=r['cap'], url=r['url'], feat=r['feat'], size=r['size'], price=r['price'],
                         parts=' · '.join(r['parts']), border=on if i == 0 else line, bg=on if i == 0 else off,
                         fg=dark if i == 0 else on) for i, r in enumerate(rooms)],
             roomName=rooms[0]['name'], roomCap=rooms[0]['cap'], priceText='{:,}원'.format(rooms[0]['rate']),
             nights=1, guests=2, booked=False, notBooked=True)
    with open(os.path.join(HERE, '..', '..', 'tools', 'ranok_landing_defaults.json'), 'w', encoding='utf-8') as fh:
        json.dump(d, fh, ensure_ascii=False, indent=1)


def real_map(w=1312, h=640):
    """Road-map style view of the south-east Jeju coast around Namwon (real places and road numbers; RANOK's pin is
    fictional). Drawn like a map app: pale land, blue sea, white roads with casing, numbered route shields, labels."""
    import math
    land, sea, park, citrus = '#EEEBE4', '#BFD6E3', '#DCE6D3', '#E6E2CF'
    # coastline from west (Seogwipo) to east (Pyoseon), y grows south
    coast = [(0, 452), (70, 446), (120, 462), (170, 452), (230, 470), (300, 480), (360, 474), (420, 488), (480, 494),
             (540, 486), (600, 498), (660, 506), (720, 500), (780, 516), (840, 522), (900, 514), (960, 528), (1020, 538),
             (1080, 530), (1140, 546), (1200, 556), (1260, 548), (1312, 560)]
    land_d = 'M0 0 H%d V%d ' % (w, coast[-1][1]) + ' '.join('L%d %d' % (x, y) for x, y in reversed(coast)) + ' Z'
    def path(pts):
        return 'M' + ' L'.join('%d %d' % p for p in pts)
    def road(pts, wdt, fill='#FFFFFF', case='#D2CCBF'):
        d = path(pts)
        return ('<path d="%s" fill="none" stroke="%s" stroke-width="%s" stroke-linecap="round" stroke-linejoin="round"/>'
                '<path d="%s" fill="none" stroke="%s" stroke-width="%s" stroke-linecap="round" stroke-linejoin="round"/>' % (d, case, wdt + 3, d, fill, wdt))
    il_jil = [(0, 400), (120, 404), (240, 418), (360, 424), (480, 436), (600, 444), (720, 448), (840, 462), (960, 474), (1080, 480), (1200, 494), (1312, 500)]
    namjo = [(668, 0), (662, 90), (676, 180), (660, 270), (670, 360), (676, 446)]
    seoseong = [(1150, 0), (1160, 120), (1176, 240), (1190, 380), (1196, 488)]
    minor = [[(240, 418), (230, 300), (250, 160), (238, 0)], [(480, 436), (500, 300), (470, 180)], [(840, 462), (850, 360), (820, 250), (840, 120)],
             [(960, 474), (978, 520)], [(600, 444), (604, 492)], [(360, 424), (352, 476)], [(720, 448), (740, 380), (800, 340), (900, 330)]]
    rng = __import__('random').Random(7)
    parcels = ''
    for _ in range(70):
        x, y = rng.randint(10, w - 60), rng.randint(40, 420)
        pw, ph = rng.randint(30, 70), rng.randint(20, 46)
        parcels += '<rect x="%d" y="%d" width="%d" height="%d" rx="2" fill="%s" opacity=".75" transform="rotate(%d %d %d)"/>' % (
            x, y, pw, ph, citrus if rng.random() < .7 else park, rng.randint(-14, 14), x, y)
    def label(x, y, t, size=15, col='#5B5850', weight=500, anchor='middle'):
        return ('<text x="%d" y="%d" font-size="%d" font-weight="%d" fill="%s" text-anchor="%s" '
                'style="paint-order:stroke;stroke:#F6F4EF;stroke-width:4px;font-family:\'Noto Sans KR\',sans-serif">%s</text>' % (x, y, size, weight, col, anchor, t))
    def shield(x, y, n, col='#2F6DB5'):
        return ('<rect x="%d" y="%d" width="44" height="22" rx="4" fill="%s"/><text x="%d" y="%d" font-size="13" font-weight="700" fill="#fff" '
                'text-anchor="middle" style="font-family:Inter,sans-serif">%s</text>' % (x - 22, y - 11, col, x, y + 5, n))
    def poi(x, y, t, col='#3E7C59', dy=-14):
        return '<circle cx="%d" cy="%d" r="6" fill="%s" stroke="#fff" stroke-width="2"/>%s' % (x, y, col, label(x, y + dy, t, 14, '#3E4A43', 500))
    pin_x, pin_y = 900, 506
    out = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d" style="display:block;width:100%%;height:auto" role="img" '
           'aria-label="라녹 위치 지도: 제주 서귀포시 남원읍 해안, 일주동로와 남조로 인근">' % (w, h),
           '<rect width="%d" height="%d" fill="%s"/>' % (w, h, sea),
           '<path d="%s" fill="%s"/>' % (land_d, land), parcels,
           '<path d="%s" fill="none" stroke="#9DBBCB" stroke-width="2"/>' % path(coast),
           ''.join(road(m, 5) for m in minor), road(namjo, 9, '#FBE3A4', '#D8B65E'), road(seoseong, 9, '#FBE3A4', '#D8B65E'),
           road(il_jil, 11, '#F7C873', '#C9983F'),
           shield(560, 428, '1132'), shield(684, 130, '1118'), shield(1172, 180, '1119'),
           label(140, 380, '서귀포 시내 방면 ←', 14, '#6B675E', 500),
           label(668, 22, '↑ 제주시 · 제주국제공항', 14, '#6B675E', 500),
           label(340, 590, '서 귀 포 앞 바 다', 16, '#6E93A8', 400),
           label(920, 610, '남 원 앞 바 다', 16, '#6E93A8', 400),
           label(700, 300, '남원읍', 20, '#3F3C36', 700), label(380, 330, '하례리', 15), label(1040, 380, '태흥리', 15), label(1240, 430, '표선면', 17, '#3F3C36', 700),
           poi(300, 478, '쇠소깍'), poi(520, 490, '위미항', '#2F6DB5'), poi(668, 452, '남원포구', '#2F6DB5', 22), poi(800, 518, '큰엉해안경승지', dy=24), poi(1250, 548, '표선해수욕장', dy=24),
           '<line x1="40" y1="%d" x2="140" y2="%d" stroke="#5B5850" stroke-width="3"/>' % (h - 34, h - 34),
           '<line x1="40" y1="%d" x2="40" y2="%d" stroke="#5B5850" stroke-width="3"/><line x1="140" y1="%d" x2="140" y2="%d" stroke="#5B5850" stroke-width="3"/>' % (h - 40, h - 28, h - 40, h - 28),
           label(90, h - 44, '2km', 13, '#5B5850', 500),
           '<g transform="translate(%d 40)"><circle r="20" fill="#fff" stroke="#D2CCBF"/><path d="M0 -13 L6 4 L0 0 L-6 4 Z" fill="#C8102E"/><text y="16" font-size="10" text-anchor="middle" fill="#5B5850" style="font-family:Inter,sans-serif">N</text></g>' % (w - 44),
           '<g transform="translate(%d %d)"><ellipse cy="2" rx="9" ry="4" fill="rgba(0,0,0,.25)"/>'
           '<path d="M0 0 C-4 -12 -18 -20 -18 -34 A18 18 0 1 1 18 -34 C18 -20 4 -12 0 0 Z" fill="#0A0F12"/><circle cy="-34" r="7" fill="#E7B070"/></g>' % (pin_x, pin_y),
           '<g transform="translate(%d %d)"><rect x="-70" y="-104" width="140" height="44" rx="6" fill="#0A0F12"/>'
           '<text y="-84" font-size="16" fill="#ECE8DF" text-anchor="middle" style="font-family:Marcellus,serif;letter-spacing:.18em">RANOK</text>'
           '<text y="-67" font-size="11" fill="#9AA5AA" text-anchor="middle" style="font-family:\'Noto Sans KR\',sans-serif">라녹 · 가상 위치</text></g>' % (pin_x, pin_y),
           '</svg>']
    return ''.join(out)


def nav_btn(side, hole, label):
    pos = 'left: 12px' if side == 'left' else 'right: 12px'
    return ('<button class="lp-arrow" aria-label="%s" onClick="{{ %s }}" style="position: absolute; %s; top: 50%%; margin-top: -28px; width: 56px; height: 56px; border: none; border-radius: 50%%; '
            'background: rgba(0,0,0,0.28); color: #ECE8DF; display: flex; align-items: center; justify-content: center; padding: 0">%s</button>'
            % (label, hole, pos, ic(side, 30, '#ECE8DF', 1)))


def landing():
    spaces, rooms = gallery_items(), villa_items()
    script = LANDING_SCRIPT.replace('__SPACES__', json.dumps(spaces, ensure_ascii=False)).replace('__ROOMS__', json.dumps(rooms, ensure_ascii=False))
    landing_defaults(spaces, rooms)
    mp = local_map(1312, 720)
    stepper = """<div style="display: flex; flex-direction: column; gap: 12px">
          <span style="font-size: 14px; letter-spacing: 0.2em; color: %(mute)s">%(lab)s</span>
          <div style="display: flex; align-items: center; gap: 16px">
            <button aria-label="%(lab)s 줄이기" onClick="{{ %(down)s }}" style="width: 48px; height: 48px; border: 1px solid #4A565C; background: transparent; font-size: 22px; color: %(txt)s">−</button>
            <span style="font-size: 22px; width: 64px; text-align: center">{{%(val)s}}%(unit)s</span>
            <button aria-label="%(lab)s 늘리기" onClick="{{ %(up)s }}" style="width: 48px; height: 48px; border: 1px solid #4A565C; background: transparent; font-size: 22px; color: %(txt)s">+</button>
          </div>
        </div>"""
    st_n = stepper % dict(mute=MUTE, txt=TXT, lab='숙박', down='nightsDown', up='nightsUp', val='nights', unit='박')
    st_g = stepper % dict(mute=MUTE, txt=TXT, lab='인원', down='guestsDown', up='guestsUp', val='guests', unit='명')
    amen = ''.join('<div style="display: flex; gap: 18px; align-items: flex-start; padding: 26px 0; border-top: 1px solid %s">%s'
                   '<div style="display: flex; flex-direction: column; gap: 6px"><span style="font-size: 17px">%s</span>'
                   '<span style="font-size: 14px; font-weight: 300; color: %s">%s</span></div></div>' % (HAIR, ic(i, 28, AMB, 1.1), t, MUTE, d)
                   for i, t, d in AMENITY)
    rules = ''.join('<div style="display: flex; flex-wrap: wrap; gap: 8px 24px; padding: 22px 0; border-top: 1px solid %s">'
                    '<span style="flex: 0 0 180px; font-size: 15px; color: %s">%s</span><span style="flex: 1 1 260px; font-size: 16px">%s</span></div>'
                    % (CHAIR, CMUTE, k, v) for k, v in RULES)
    hero_url = find_photo('ranok', pick('r14_exterior_aerial', 'r00_main_bluehour'))
    about_url = find_photo('ranok', pick('r15_entrance_stonewall', 'r11_jacuzzi', 'r02_1000_terrace'))
    sec_head = ('<div style="display: flex; flex-direction: column; gap: 14px">'
                '<span style="%s; font-size: 13px; letter-spacing: 0.3em; color: %s">%%s</span>'
                '<h2 style="margin: 0; font-weight: 300; font-size: 36px; line-height: 1.45">%%s</h2></div>' % (MAR, AMB))

    root = """<div style="width: 100%%; min-height: 100vh; box-sizing: border-box; background: %(bg)s; color: %(txt)s; %(ks)s">

  <div class="lp-pad" style="position: sticky; top: 0; z-index: 5; display: flex; flex-wrap: wrap; gap: 14px 18px; justify-content: space-between; align-items: center; padding: 20px clamp(16px, 4vw, 64px); background: rgba(10,15,18,.92); border-bottom: 1px solid %(hair)s">
    %(logo)s
    <div style="display: flex; flex-wrap: wrap; align-items: center; gap: 14px 28px; %(mar)s; font-size: 13px; letter-spacing: 0.2em">
      <a href="#about">ABOUT</a><a href="#space">SPACE</a><a href="#villas">VILLAS</a><a href="#amenity">AMENITY</a><a href="#guide">GUIDE</a><a href="#location">LOCATION</a>
      <a href="#reserve" style="%(ks)s; letter-spacing: 0.1em; padding: 11px 20px; background: %(cream)s; color: %(cink)s">예약하기</a>
    </div>
  </div>

  <div style="position: relative; height: min(86vh, 860px); min-height: 520px; background: #000 url(%(hero)s) center/cover; overflow: hidden">
    <div style="position: absolute; inset: 0; background: linear-gradient(180deg, rgba(10,15,18,.15) 40%%, rgba(10,15,18,.85))"></div>
    <div class="lp-pad" style="position: absolute; left: clamp(16px, 4vw, 64px); right: clamp(16px, 4vw, 64px); bottom: 64px; display: flex; flex-wrap: wrap; justify-content: space-between; align-items: flex-end; gap: 28px">
      <div style="display: flex; flex-direction: column; gap: 16px">
        <span style="%(mar)s; font-size: 14px; letter-spacing: 0.32em; color: %(amb)s">JEJU · OCEANFRONT PRIVATE POOL VILLA</span>
        <h1 style="margin: 0; %(mar)s; font-weight: 400; font-size: clamp(56px, 9vw, 120px); line-height: .95; letter-spacing: 0.06em">RANOK</h1>
        <p style="margin: 0; font-weight: 300; font-size: 20px; line-height: 1.7">바다 바로 앞, 돌담 안의 독채 세 동.<br><span style="%(mar)s; font-size: 16px; letter-spacing: 0.08em; color: %(mute)s">Sea air. Open horizon. Nowhere to be.</span></p>
      </div>
      <a href="#reserve" style="padding: 16px 28px; border: 1px solid %(txt)s; font-size: 15px; letter-spacing: 0.1em">객실 예약 →</a>
    </div>
  </div>

  <div id="about" style="padding: 150px clamp(16px, 4vw, 64px) 0; max-width: 1312px; margin: 0 auto; display: flex; flex-wrap: wrap; gap: 56px; align-items: center">
    <div style="flex: 1 1 420px; display: flex; flex-direction: column; gap: 28px">
      %(h_about)s
      <p style="margin: 0; font-weight: 300; font-size: 17px; line-height: 2; color: %(mute)s">라녹(RANOK)은 '아침'이라는 뜻입니다. 서귀포 남원 바닷가, 현무암 돌담으로 둘러싼 대지에 독채 세 동을 낮게 앉혔습니다. 노출 콘크리트와 삼나무, 석회 미장으로 꾸밈을 덜어내고, 모든 방의 창을 수평선에 맞췄습니다.</p>
      <div style="display: grid; grid-template-columns: repeat(auto-fit, minmax(150px, 1fr)); gap: 18px; border-top: 1px solid %(hair)s; padding-top: 26px">
        <div><div style="%(mar)s; font-size: 34px">3</div><div style="font-size: 14px; color: %(mute)s">독채 · 동</div></div>
        <div><div style="%(mar)s; font-size: 34px">12</div><div style="font-size: 14px; color: %(mute)s">공간 · 사진 갤러리</div></div>
        <div><div style="%(mar)s; font-size: 34px">16:00</div><div style="font-size: 14px; color: %(mute)s">체크인 · 11:00 체크아웃</div></div>
      </div>
    </div>
    <div style="flex: 1 1 460px; aspect-ratio: 4 / 3; background: #000 url(%(about)s) center/cover"></div>
  </div>

  <div id="space" style="padding: 150px clamp(16px, 4vw, 64px) 0; max-width: 1312px; margin: 0 auto; display: flex; flex-direction: column; gap: 32px">
    <div style="display: flex; flex-wrap: wrap; justify-content: space-between; align-items: flex-end; gap: 18px">
      %(h_space)s
      <span style="%(mar)s; font-size: 15px; letter-spacing: 0.2em; color: %(mute)s">{{spNo}}</span>
    </div>
    <div style="position: relative; width: 100%%; aspect-ratio: 3 / 2; background: #000; overflow: hidden"><img src="{{sp.url}}" alt="{{sp.ko}}" style="position: absolute; inset: 0; width: 100%%; height: 100%%; object-fit: cover; display: block">
      %(sprev)s%(snext)s
      <div style="position: absolute; left: 0; right: 0; bottom: 0; padding: 60px 28px 24px; background: linear-gradient(0deg, rgba(10,15,18,.85), rgba(10,15,18,0)); display: flex; flex-wrap: wrap; gap: 6px 18px; align-items: baseline">
        <span style="%(mar)s; font-size: 14px; letter-spacing: 0.24em; color: %(amb)s">{{sp.en}}</span>
        <span style="font-size: 22px">{{sp.ko}}</span>
        <span style="font-size: 16px; font-weight: 300; color: %(mute)s">{{sp.cap}}</span>
      </div>
    </div>
    <div style="display: grid; grid-template-columns: repeat(auto-fill, minmax(150px, 1fr)); gap: 10px">
      <sc-for list="{{spaces}}" as="t" hint-placeholder-count="12">
        <button onClick="{{ t.pick }}" aria-label="{{t.ko}}" style="padding: 0; border: 2px solid {{t.ring}}; background: #000; color: %(txt)s; text-align: left; opacity: {{t.dim}}">
          <img src="{{t.url}}" alt="" style="display: block; width: 100%%; aspect-ratio: 3 / 2; object-fit: cover">
          <div style="padding: 8px 10px; font-size: 13px; %(ks)s">{{t.ko}}</div>
        </button>
      </sc-for>
    </div>
  </div>

  <div id="villas" class="lp-pad" style="padding: 150px clamp(16px, 4vw, 64px) 0; max-width: 1312px; margin: 0 auto; display: flex; flex-direction: column; gap: 40px">
    %(h_villas)s
    <div style="display: grid; grid-template-columns: repeat(auto-fit, minmax(min(100%%, 360px), 1fr)); gap: 28px">
      <sc-for list="{{rooms}}" as="rm" hint-placeholder-count="3">
        <div style="display: flex; flex-direction: column; background: #0F161A; border: 1px solid %(hair)s">
          <img src="{{rm.url}}" alt="{{rm.name}}" style="display: block; width: 100%%; aspect-ratio: 4 / 3; object-fit: cover; background: #000">
          <div style="padding: 28px; display: flex; flex-direction: column; gap: 14px; flex: 1">
            <span style="%(mar)s; font-size: 32px; line-height: 1">{{rm.name}}</span>
            <span style="font-size: 15px; color: %(amb)s">{{rm.size}} · {{rm.cap}}</span>
            <span style="font-size: 15px; font-weight: 300; color: %(mute)s">{{rm.feat}}</span>
            <p style="margin: 4px 0 0; padding: 14px 0 0; border-top: 1px solid %(hair)s; font-size: 14px; line-height: 1.9; color: %(txt)s">{{rm.parts}}</p>
            <div style="margin-top: auto; padding-top: 18px; display: flex; justify-content: space-between; align-items: center; gap: 12px; border-top: 1px solid %(hair)s">
              <span style="font-size: 16px">{{rm.price}}</span>
              <a href="#reserve" onClick="{{ rm.pick }}" style="font-size: 14px; color: %(amb)s">이 객실 예약 →</a>
            </div>
          </div>
        </div>
      </sc-for>
    </div>
  </div>

  <div id="amenity" style="padding: 150px clamp(16px, 4vw, 64px) 0; max-width: 1312px; margin: 0 auto; display: flex; flex-wrap: wrap; gap: 48px">
    <div style="flex: 1 1 320px">%(h_amen)s</div>
    <div style="flex: 2 1 520px; display: grid; grid-template-columns: repeat(auto-fit, minmax(240px, 1fr)); column-gap: 40px">%(amen)s</div>
  </div>

  <div id="guide" style="margin-top: 150px; padding: 110px clamp(16px, 4vw, 64px); background: %(cream)s; color: %(cink)s">
    <div style="max-width: 1100px; margin: 0 auto; display: flex; flex-direction: column; gap: 36px">
      <div style="display: flex; flex-direction: column; gap: 12px"><span style="%(mar)s; font-size: 13px; letter-spacing: 0.3em; color: %(cmute)s">GUIDE</span><h2 style="margin: 0; font-weight: 400; font-size: 34px">이용 안내</h2></div>
      <div>%(rules)s</div>
    </div>
  </div>

  <div id="location" style="padding: 150px clamp(16px, 4vw, 64px) 0; max-width: 1312px; margin: 0 auto; display: flex; flex-direction: column; gap: 32px">
    %(h_loc)s
    %(map)s
    <div style="display: flex; flex-wrap: wrap; gap: 12px 40px; font-size: 16px; font-weight: 300; color: %(mute)s">
      <span>제주특별자치도 서귀포시 남원읍 (가상 주소)</span><span>제주국제공항 → 남조로(1118) 경유 차로 약 1시간</span><span>서귀포 시내 → 일주동로(1132) 약 25분</span><span>독채별 전용 주차</span>
    </div>
    <p style="margin: 0; font-size: 13px; font-weight: 300; color: %(mute)s">주변 지명과 도로 번호는 실제 기준이며, 라녹의 위치는 가상입니다.</p>
  </div>

  <div id="reserve" style="padding: 150px clamp(16px, 4vw, 64px); max-width: 1312px; margin: 0 auto; display: flex; flex-wrap: wrap; gap: 56px">
    <div style="flex: 1 1 440px; display: flex; flex-direction: column; gap: 34px">
      <span style="%(mar)s; font-size: 13px; letter-spacing: 0.3em; color: %(amb)s">RESERVATION</span>
      <h2 style="margin: 0; font-weight: 300; font-size: 44px; line-height: 1.35">바다 앞에서<br>하룻밤.</h2>
      <div style="display: flex; flex-direction: column; gap: 12px">
        <span style="font-size: 14px; letter-spacing: 0.2em; color: %(mute)s">객실</span>
        <sc-for list="{{rooms}}" as="room" hint-placeholder-count="3">
          <button onClick="{{ room.pick }}" style="text-align: left; min-height: 64px; padding: 18px 24px; %(mar)s; font-size: 20px; border: 1px solid {{room.border}}; background: {{room.bg}}; color: {{room.fg}}">{{room.name}}<span style="%(ks)s; font-size: 14px; font-weight: 300; margin-left: 14px">{{room.cap}}</span></button>
        </sc-for>
      </div>
      <div style="display: flex; flex-wrap: wrap; gap: 36px">
        %(stn)s
        %(stg)s
      </div>
    </div>
    <div style="flex: 1 1 380px; box-sizing: border-box; padding: 44px; background: %(cream)s; color: %(cink)s; display: flex; flex-direction: column; gap: 24px; align-self: flex-start">
      <span style="%(mar)s; font-size: 13px; letter-spacing: 0.3em; color: %(cmute)s">YOUR STAY</span>
      <span style="%(mar)s; font-size: 42px; line-height: 1.1">{{roomName}}</span>
      <div style="display: flex; flex-direction: column; gap: 10px; font-size: 17px; font-weight: 300"><span>{{nights}}박 · {{guests}}명 · {{roomCap}}</span><span>요금 {{priceText}} <span style="font-size: 13px; opacity: .7">(비수기 주중 기준)</span></span></div>
      <sc-if value="{{ notBooked }}" hint-placeholder-val="{{ true }}">
        <button onClick="{{ book }}" style="min-height: 56px; padding: 18px; %(ks)s; font-size: 16px; letter-spacing: 0.14em; background: %(cink)s; color: %(cream)s; border: none">예약 요청하기</button>
      </sc-if>
      <sc-if value="{{ booked }}" hint-placeholder-val="{{ false }}">
        <div style="padding: 18px; font-size: 16px; line-height: 1.6; border: 1px solid %(cink)s">예약 요청이 접수되었습니다. (포트폴리오용 시연 화면입니다)</div>
      </sc-if>
    </div>
  </div>

  <div style="padding: 56px clamp(16px, 4vw, 64px); background: #070B0D; display: flex; flex-wrap: wrap; gap: 24px 48px; justify-content: space-between; align-items: center; font-size: 13px; color: %(mute)s">
    %(logo)s
    <div style="display: flex; flex-wrap: wrap; gap: 12px 32px"><span>주소 제주특별자치도 서귀포시 남원읍 (가상 주소)</span><span>문의 064-555-0108</span><span>포트폴리오용 가상 브랜드입니다. 정보는 비슷한 실제 숙소를 참고했습니다.</span></div>
  </div>
</div>""" % dict(bg=BG, txt=TXT, mute=MUTE, amb=AMB, cream=CREAM, cink=CINK, cmute=CMUTE, chair=CHAIR, hair=HAIR, mar=MAR, ks=KS,
                logo=logo(22), hero=hero_url, about=about_url,
                h_about=sec_head % ('ABOUT', '돌담 안의 세 채,<br>창은 모두 수평선을 향해 있어요.'),
                h_space=sec_head % ('SPACE', '공간 둘러보기'),
                h_villas=sec_head % ('VILLAS', '독채 세 동'),
                h_amen=sec_head % ('AMENITY', '머무는 동안<br>쓸 수 있는 것들'),
                h_loc=sec_head % ('LOCATION', '오시는 길'),
                sprev=nav_btn('left', 'spPrev', '이전 공간'), snext=nav_btn('right', 'spNext', '다음 공간'),
                map='<div style="border: 1px solid %s; overflow: hidden; border-radius: 4px">%s</div>' % (HAIR, real_map()),
                amen=amen, rules=rules, stn=st_n, stg=st_g)
    css = ('a{color:%s;text-decoration:none}a:hover{color:%s}\nbutton{cursor:pointer}\nhtml{scroll-behavior:smooth}\n' % (TXT, AMB)
           + '@media (max-width:640px){.lp-arrow{width:36px !important;height:36px !important;margin-top:-18px !important}.lp-arrow svg{width:20px;height:20px}'
           '.lp-pad{padding-left:20px !important;padding-right:20px !important}div.lp-pad[style*="bottom: 64px"]{left:20px !important;right:20px !important;padding:0 !important}}\n')
    root, css = desktop1920(root, css)
    write('Landing.dc.html', page('RANOK 숙소 홈페이지와 예약', DESKTOP_W, 5300, root, css, script))


if __name__ == '__main__':
    # banner and card news are now promo-style (generators/promo/build.py, cards.py)
    detail()
    landing()
    print('ok')
