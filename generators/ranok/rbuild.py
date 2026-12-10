import os
import sys as _sys
_sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'common'))
from photo import grain_css, with_photo, find_photo  # noqa: E402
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
FONTS = ('<link href="https://fonts.googleapis.com/css2?family=Marcellus&amp;family=Noto+Serif+KR:wght@300;400;500'
         '&amp;display=swap" rel="stylesheet">')
EMPTY_SCRIPT = 'class Component extends DCLogic { renderVals() { return {}; } }'


def page(title, w, h, root, css='', script=EMPTY_SCRIPT):
    return ('<!doctype html>\n<html lang="ko">\n<head>\n<meta charset="utf-8">\n<title>%s</title>\n'
            '<script src="./support.js"></script>\n</head>\n<body>\n<x-dc>\n<helmet>\n%s\n<style>\nbody{margin:0;background:%s;word-break:keep-all}\n%s</style>\n</helmet>\n'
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
    <p style="margin: 0; %(ks)s; font-weight: 300; font-size: 19px; color: %(mute)s">바다향. 탁 트인 수평선. 일렁이는 파도. 서둘러 갈 곳은 없어.</p>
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
    <p style="margin: 0; %(ks)s; font-weight: 300; font-size: 22px; color: #C9D0D3">너의 하루가 바다와 함께 흐르게.</p>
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
    hero = with_photo(sea_scene(740, 860, 2, hz=.6, right=.56, seed=5), 'ranok', 'r03_1700_bluehour')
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
        sc = with_photo(room_scene(740, 380, t, v, seed=11 + v), 'ranok', ROOM_PHOTO[v])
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
    <p style="margin: 0; font-weight: 300; font-size: 17px; line-height: 1.9; color: %(mute)s">바다향. 탁 트인 수평선. 일렁이는 파도. 서둘러 갈 곳은 없어.</p>
  </div>

  <div style="padding: 130px 60px 0; display: flex; flex-direction: column; align-items: center; gap: 26px; text-align: center">
    <span style="%(mar)s; font-size: 13px; letter-spacing: 0.3em; color: %(amb)s">01 — RANOK</span>
    <h2 style="margin: 0; font-weight: 300; font-size: 32px; line-height: 1.55">'아침'이라는 뜻.<br>바다 위로 해가 뜨는 순간을 위해 지은 집.</h2>
    <p style="margin: 0; max-width: 560px; font-weight: 300; font-size: 17px; line-height: 1.9; color: %(mute)s">노출 콘크리트와 우드, 통창 하나. 꾸밈은 최소로 덜어내고 빛과 바다가 인테리어를 대신합니다.</p>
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
      <h2 style="margin: 0; %(mar)s; font-weight: 400; font-size: 50px; line-height: 1.24">Let your days<br>flow with the sea.</h2>
      <span style="%(mar)s; font-size: 13px; letter-spacing: 0.34em; color: %(mute)s">RANOK · 아침이라는 뜻</span>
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
LANDING_SCRIPT = r'''class Component extends DCLogic {
  constructor(props) {
    super(props);
    this.state = { time: 2, room: 0, nights: 1, guests: 2, booked: false };
  }
  renderVals() {
    const s = this.state;
    const times = [
      { label: '프라이빗 온수풀', copy: '사계절 데워 둔 물, 수평선과 높이를 맞춘 풀.' },
      { label: '오션뷰 자쿠지', copy: '따뜻한 물에 몸을 담그고 바다만 바라보는 시간.' },
      { label: '통창 욕조', copy: '욕조 너머로 파도가 보이는 바스룸.' },
      { label: '침실', copy: '눈을 뜨면 가장 먼저 바다가 보이는 침대.' }
    ];
    const rooms = [
      { name: 'Horizon Room', cap: '기준 2인 · 최대 3인', desc: '오션뷰 자쿠지와 통창 욕조, 1베드 독채', rate: 298000, max: 3 },
      { name: 'Tide Suite', cap: '기준 4인 · 최대 4인', desc: '야외 온수 풀과 노천탕, 루프탑 데크가 있는 2베드 독채', rate: 400000, max: 4 },
      { name: 'Salt House', cap: '기준 4인 · 최대 6인', desc: '본채와 별채, 온수 풀 · 노천탕 · 바비큐 마당', rate: 600000, max: 6 }
    ];
    const on = '#ECE8DF', off = 'transparent', line = '#3A474D', dark = '#0A0F12';
    return {
      o: {
        t0: s.time === 0 ? 1 : 0, t1: s.time === 1 ? 1 : 0, t2: s.time === 2 ? 1 : 0, t3: s.time === 3 ? 1 : 0,
        r0: s.room === 0 ? 1 : 0, r1: s.room === 1 ? 1 : 0, r2: s.room === 2 ? 1 : 0
      },
      timeLabel: times[s.time].label,
      timeCopy: times[s.time].copy,
      times: times.map((t, i) => ({
        label: t.label,
        border: i === s.time ? on : line,
        bg: i === s.time ? on : off,
        fg: i === s.time ? dark : on,
        pick: () => this.setState({ time: i })
      })),
      timePrev: () => this.setState({ time: (s.time + 3) % 4 }),
      timeNext: () => this.setState({ time: (s.time + 1) % 4 }),
      rooms: rooms.map((r, i) => ({
        name: r.name,
        cap: r.cap,
        border: i === s.room ? on : line,
        bg: i === s.room ? on : off,
        fg: i === s.room ? dark : on,
        pick: () => this.setState({ room: i, guests: Math.min(s.guests, r.max), booked: false })
      })),
      roomPrev: () => this.setState({ room: (s.room + 2) % 3, guests: Math.min(s.guests, rooms[(s.room + 2) % 3].max), booked: false }),
      roomNext: () => this.setState({ room: (s.room + 1) % 3, guests: Math.min(s.guests, rooms[(s.room + 1) % 3].max), booked: false }),
      roomName: rooms[s.room].name,
      roomDesc: rooms[s.room].desc,
      priceText: (rooms[s.room].rate * s.nights).toLocaleString('ko-KR') + '원',
      roomCap: rooms[s.room].cap,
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
}'''


def layer(sc, hole, label=None):
    return ('<div style="position: absolute; left: 0; top: 0; width: 100%%; height: 100%%; opacity: {{%s}}; transition: opacity 0.9s ease">%s</div>'
            % (hole, sc.svg('display:block;width:100%;height:100%', label=label)))


def nav_btn(side, hole, label):
    pos = 'left: 12px' if side == 'left' else 'right: 12px'
    return ('<button aria-label="%s" onClick="{{ %s }}" style="position: absolute; %s; top: 50%%; margin-top: -28px; width: 56px; height: 56px; border: none; border-radius: 50%%; '
            'background: rgba(0,0,0,0.28); color: #ECE8DF; display: flex; align-items: center; justify-content: center; padding: 0">%s</button>'
            % (label, hole, pos, ic(side, 30, '#ECE8DF', 1)))


def landing():
    labels = [sp[3] for sp in SPACES]
    hero_layers = ''.join(layer(with_photo(sea_scene(1312, 656, t, hz=.56, right=.42, seed=20 + t), 'ranok', pick(SPACES[t][0], SPACES[t][1])), 'o.t%d' % t, '라녹 %s' % labels[t]) for t in range(4))
    room_layers = ''.join(layer(with_photo(room_scene(1312, 600, t, v, seed=30 + v), 'ranok', ROOM_PHOTO[v]), 'o.r%d' % v) for v, t in ((0, 2), (1, 0), (2, 3)))
    mp = local_map(1312, 720)
    stepper = '''<div style="display: flex; flex-direction: column; gap: 12px">
          <span style="font-size: 14px; letter-spacing: 0.2em; color: %(mute)s">%(lab)s</span>
          <div style="display: flex; align-items: center; gap: 16px">
            <button aria-label="%(lab)s 줄이기" onClick="{{ %(down)s }}" style="width: 48px; height: 48px; border: 1px solid #4A565C; background: transparent; font-size: 22px; color: %(txt)s">−</button>
            <span style="font-size: 22px; width: 64px; text-align: center">{{%(val)s}}%(unit)s</span>
            <button aria-label="%(lab)s 늘리기" onClick="{{ %(up)s }}" style="width: 48px; height: 48px; border: 1px solid #4A565C; background: transparent; font-size: 22px; color: %(txt)s">+</button>
          </div>
        </div>'''
    st_n = stepper % dict(mute=MUTE, txt=TXT, lab='숙박', down='nightsDown', up='nightsUp', val='nights', unit='박')
    st_g = stepper % dict(mute=MUTE, txt=TXT, lab='인원', down='guestsDown', up='guestsUp', val='guests', unit='명')
    info = ''
    for name, lab, val in INFO:
        info += ('<div style="display: flex; flex-direction: column; gap: 10px">%s<span style="font-size: 13px; color: %s">%s</span>'
                 '<span style="font-size: 17px; color: %s">%s</span></div>' % (ic(name, 30, CINK, 1.1), CMUTE, lab, CINK, val))

    root = '''<div style="width: 100%%; min-height: 100vh; box-sizing: border-box; background: %(bg)s; color: %(txt)s; %(ks)s">

  <div style="display: flex; flex-wrap: wrap; gap: 18px; justify-content: space-between; align-items: center; padding: 26px 64px">
    %(logo)s
    <div style="display: flex; flex-wrap: wrap; align-items: center; gap: 30px; %(mar)s; font-size: 13px; letter-spacing: 0.2em">
      <a href="#rooms">ROOMS</a><a href="#local">LOCAL</a><a href="#info">INFO</a>
      <a href="#reserve" style="%(ks)s; letter-spacing: 0.1em; padding: 12px 22px; border: 1px solid #4A565C">예약</a>
    </div>
  </div>

  <div style="padding: 16px 64px 0; max-width: 1440px; margin: 0 auto; box-sizing: border-box">
    <div style="position: relative; width: 100%%; padding-bottom: 50%%; overflow: hidden; background: #000">
      %(hero)s
      %(tprev)s%(tnext)s
      <span style="position: absolute; left: 28px; bottom: 22px; %(mar)s; font-size: 14px; letter-spacing: 0.24em; color: %(txt)s">{{timeLabel}}</span>
    </div>
    <div style="display: flex; flex-wrap: wrap; justify-content: center; gap: 10px; margin-top: 28px">
      <sc-for list="{{times}}" as="t" hint-placeholder-count="4">
        <button onClick="{{ t.pick }}" style="min-height: 44px; padding: 10px 22px; %(ks)s; font-size: 14px; letter-spacing: 0.08em; border: 1px solid {{t.border}}; background: {{t.bg}}; color: {{t.fg}}">{{t.label}}</button>
      </sc-for>
    </div>
    <div style="display: flex; flex-direction: column; align-items: center; gap: 20px; padding-top: 84px; text-align: center">
      <h1 style="margin: 0; font-weight: 300; font-size: 34px; line-height: 1.7">바다향. 탁 트인 수평선.<br>일렁이는 파도. 서둘러 갈 곳은 없어.</h1>
      <p style="margin: 0; %(mar)s; font-size: 14px; letter-spacing: 0.24em; color: %(mute)s">SEA AIR. OPEN HORIZON. ROLLING WAVES. NOWHERE TO BE.</p>
      <p style="margin: 10px 0 0; font-weight: 300; font-size: 17px; color: %(txt)s">{{timeCopy}}</p>
    </div>
  </div>

  <div id="rooms" style="padding: 170px 64px 0; max-width: 1440px; margin: 0 auto; box-sizing: border-box; display: flex; flex-direction: column; gap: 48px">
    <div style="display: flex; flex-direction: column; align-items: center; gap: 18px; text-align: center">
      <h2 style="margin: 0; %(mar)s; font-weight: 400; font-size: 36px; letter-spacing: 0.16em">ROOMS</h2>
      <p style="margin: 0; font-weight: 300; font-size: 18px; line-height: 1.8; color: %(mute)s">모든 객실에서 수평선이 보입니다.<br>방마다 다른 방식으로 바다를 들입니다.</p>
    </div>
    <div style="position: relative; width: 100%%; padding-bottom: 45.73%%; overflow: hidden; background: #000">
      %(rooms)s
      %(rprev)s%(rnext)s
      <a href="#reserve" style="position: absolute; right: 28px; bottom: 22px; font-size: 14px; color: %(txt)s">자세히 보기 →</a>
    </div>
    <div style="display: flex; flex-wrap: wrap; justify-content: space-between; align-items: flex-end; gap: 24px">
      <div style="display: flex; flex-direction: column; gap: 10px">
        <span style="%(mar)s; font-size: 40px; line-height: 1">{{roomName}}</span>
        <span style="font-weight: 300; font-size: 16px; color: %(mute)s">{{roomDesc}} {{roomCap}}.</span>
      </div>
      <div style="display: flex; flex-wrap: wrap; gap: 10px">
        <sc-for list="{{rooms}}" as="rm" hint-placeholder-count="3">
          <button onClick="{{ rm.pick }}" style="min-height: 44px; padding: 10px 20px; %(mar)s; font-size: 14px; letter-spacing: 0.08em; border: 1px solid {{rm.border}}; background: {{rm.bg}}; color: {{rm.fg}}">{{rm.name}}</button>
        </sc-for>
      </div>
    </div>
  </div>

  <div id="local" style="padding: 170px 64px 0; max-width: 1440px; margin: 0 auto; box-sizing: border-box; display: flex; flex-direction: column; gap: 44px">
    <div style="display: flex; flex-direction: column; align-items: center; gap: 12px; text-align: center">
      <span style="%(mar)s; font-size: 13px; letter-spacing: 0.3em; color: %(amb)s">LOCAL</span>
      <h2 style="margin: 0; font-weight: 400; font-size: 34px">주변 명소</h2>
    </div>
    %(map)s
    <p style="margin: 0; text-align: center; font-size: 13px; font-weight: 300; color: %(mute)s">지도와 장소 이름은 가상 브랜드를 위한 일러스트입니다.</p>
  </div>

  <div id="info" style="margin-top: 170px; padding: 120px 64px; background: %(cream)s; color: %(cink)s">
    <div style="max-width: 1100px; margin: 0 auto; display: flex; flex-direction: column; gap: 44px">
      <div style="display: flex; flex-direction: column; align-items: center; gap: 12px; text-align: center">
        <span style="%(mar)s; font-size: 12px; letter-spacing: 0.3em; color: %(cmute)s">INFORMATION</span>
        <h2 style="margin: 0; font-weight: 400; font-size: 34px">숙소 정보</h2>
      </div>
      <div style="border-top: 1px solid %(chair)s; padding-top: 48px; display: grid; grid-template-columns: repeat(auto-fit, minmax(240px, 1fr)); gap: 48px 40px">
        %(info)s
      </div>
    </div>
  </div>

  <div id="reserve" style="padding: 160px 64px; max-width: 1440px; margin: 0 auto; box-sizing: border-box; display: flex; flex-wrap: wrap; gap: 56px">
    <div style="flex: 1 1 440px; display: flex; flex-direction: column; gap: 34px">
      <span style="%(mar)s; font-size: 13px; letter-spacing: 0.3em; color: %(amb)s">RESERVE</span>
      <h2 style="margin: 0; font-weight: 300; font-size: 48px; line-height: 1.35">바다 앞에서<br>하룻밤.</h2>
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
      <div style="display: flex; flex-direction: column; gap: 10px; font-size: 17px; font-weight: 300"><span>{{nights}}박 · {{guests}}명</span><span>요금 {{priceText}} <span style="font-size: 13px; opacity: .7">(비수기 주중 기준)</span></span></div>
      <sc-if value="{{ notBooked }}" hint-placeholder-val="{{ true }}">
        <button onClick="{{ book }}" style="min-height: 56px; padding: 18px; %(ks)s; font-size: 16px; letter-spacing: 0.14em; background: %(cink)s; color: %(cream)s; border: none">예약 요청하기</button>
      </sc-if>
      <sc-if value="{{ booked }}" hint-placeholder-val="{{ false }}">
        <div style="padding: 18px; font-size: 16px; line-height: 1.6; border: 1px solid %(cink)s">예약 요청이 접수되었습니다. (포트폴리오용 시연 화면입니다)</div>
      </sc-if>
    </div>
  </div>

  <div style="padding: 56px 64px; background: #070B0D; display: flex; flex-wrap: wrap; gap: 24px 48px; justify-content: space-between; align-items: center; font-size: 13px; color: %(mute)s">
    %(logo)s
    <div style="display: flex; flex-wrap: wrap; gap: 12px 32px"><span>주소 제주특별자치도 서귀포시 남원읍 (가상 주소)</span><span>문의 064-555-0108</span><span>포트폴리오용 가상 브랜드입니다.</span></div>
  </div>
</div>''' % dict(bg=BG, txt=TXT, mute=MUTE, amb=AMB, cream=CREAM, cink=CINK, cmute=CMUTE, chair=CHAIR, mar=MAR, ks=KS,
                logo=logo(22), hero=hero_layers, rooms=room_layers,
                tprev=nav_btn('left', 'timePrev', '이전 시간대'), tnext=nav_btn('right', 'timeNext', '다음 시간대'),
                rprev=nav_btn('left', 'roomPrev', '이전 객실'), rnext=nav_btn('right', 'roomNext', '다음 객실'),
                map=mp.svg('display:block;width:100%;height:auto', label='라녹 주변 명소 일러스트 지도'),
                info=info, stn=st_n, stg=st_g)
    css = ('a{color:%s;text-decoration:none}a:hover{color:%s}\nbutton{cursor:pointer}\n' % (TXT, AMB))
    write('Landing.dc.html', page('RANOK 랜딩페이지와 예약', 1440, 5300, root, css, LANDING_SCRIPT))


if __name__ == '__main__':
    # banner and card news are now promo-style (generators/promo/build.py, cards.py)
    detail()
    landing()
    print('ok')
