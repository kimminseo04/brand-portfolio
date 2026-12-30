"""포트폴리오 최종본: 기획 사례 3편 + 결과물 → portfolio/index.html (사이트) · portfolio.pdf (A4, portfolio_capture.js가 출력)

순서
  node tools/portfolio_capture.js shots   # 웹 화면·STILL 상세 캡처 → portfolio/_src/
  pip install markdown                    # 처음 한 번 (portfolio.py가 원고 .md를 HTML로 바꿀 때 씀)
  python3 tools/portfolio.py              # portfolio/index.html, portfolio/img/
  node tools/portfolio_capture.js pdf     # portfolio/portfolio.pdf

원고는 docs/portfolio/*_case.md 그대로 읽고, 내부 작업용 표시만 뺀다:
[확정] 표시, 표시 규칙 줄, 저장소 파일 경로, '출처'·'면접에서 받을 만한 질문' 절, 파일·위치 열.
이름·연락처는 개인 정보라 자리표시([이름], [연락처])로 둔다.
"""
import html
import os
import re
import shutil

import markdown
from PIL import Image

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, 'portfolio')
IMG = os.path.join(OUT, 'img')
SRC = os.path.join(OUT, '_src')


def p(*a):
    return os.path.join(ROOT, *a)


# ───────── images ─────────
def img(src, name, width, max_h=None):
    """Resize (and optionally keep only the top max_h px of a tall page) into portfolio/img/name.jpg."""
    im = Image.open(src).convert('RGB')
    if im.width > width:
        im = im.resize((width, round(im.height * width / im.width)), Image.LANCZOS)
    if max_h and im.height > max_h:
        im = im.crop((0, 0, im.width, max_h))
    out = os.path.join(IMG, name + '.jpg')
    im.save(out, 'JPEG', quality=84, optimize=True, progressive=True)
    return 'img/%s.jpg' % name, im.width, im.height


FB = lambda b, n: p('exports', 'final_boards', b, n + '.jpg')
CARD = lambda folder, n: p('exports', 'cards_web', folder, '4x5_feed', n + '.jpg')


def fig(src, name, cap, width=1080, max_h=None, cls=''):
    path, w, h = img(src, name, width, max_h)
    return ('<figure class="%s"><img src="%s" width="%d" height="%d" alt="%s" loading="lazy">'
            '<figcaption>%s</figcaption></figure>' % (cls, path, w, h, html.escape(cap), cap))


def tall(src, name, cap, width=860):
    """A long page: full image in a scroll frame on screen; in print only the top of the frame shows."""
    path, w, h = img(src, name, width)
    return ('<figure class="tall"><div class="frame"><img src="%s" width="%d" height="%d" alt="%s" loading="lazy"></div>'
            '<figcaption>%s <span class="hint">(화면에서는 안에서 스크롤)</span></figcaption></figure>'
            % (path, w, h, html.escape(cap), cap))


def video(base, cap):
    """Ad film: plays on screen from exports/video/final; the print/PDF shows the end card."""
    poster, w, h = img(p('exports', 'video', 'cards', base + '_end_16x9.png'), base + '_end', 1280)
    return ('<figure class="video"><video controls preload="none" poster="%s" width="%d" height="%d">'
            '<source src="../exports/video/final/%s_60s_16x9.mp4" type="video/mp4"></video>'
            '<img class="poster" src="%s" width="%d" height="%d" alt="광고영상 마지막 장면">'
            '<figcaption>%s</figcaption></figure>' % (poster, w, h, base, poster, w, h, cap))


def grid(cols, *items):
    return '<div class="grid g%d">%s</div>' % (cols, ''.join(items))


# ───────── case text ─────────
PATH_CODE = re.compile(r'`([^`]*(?:/|\.md|\.html|\.mp4|\.py|\.json)[^`]*|#[a-z-]+)`')


def clean_md(text):
    lines = text.split('\n')
    out, skip = [], False
    for ln in lines:
        if ln.startswith('## '):
            skip = ln.startswith('## 출처') or ln.startswith('## 면접에서')
        if skip or ln.startswith('# ') or ln.startswith('> 표시 규칙') or ln.strip() == '---':
            continue
        out.append(ln)
    s = '\n'.join(out)
    s = s.replace('**[확정]** ', '').replace('**[확정]**', '').replace(' [확정]', '').replace('[확정] ', '')
    s = re.sub(r'\*\*\[확정\] ([^*]+)\*\*', r'**\1**', s)
    # "(`docs/FACTS.md`, 2026-12-10 기준)" → "(2026-12-10 기준)", "(`a`)" → ""
    s = re.sub(r'\(\s*(?:%s\s*[,·]?\s*)+\)' % PATH_CODE.pattern, '', s)
    s = re.sub(r'\(\s*((?:%s\s*[,·]?\s*)+)([^()`]+)\)' % PATH_CODE.pattern, lambda m: '(' + m.group(m.lastindex).strip() + ')', s)
    s = re.sub(r'\s*(?:[—·,]\s*)?' + PATH_CODE.pattern + r'(?:\s*[,·]\s*' + PATH_CODE.pattern + r')*', '', s)
    s = re.sub(r'\[([^\]]+)\]\((?!https?://)[^)]+\)', r'\1', s)  # internal .md links → plain text
    s = s.replace('(PR #34)', '').replace(', PR #37)', ')').replace('이슈 #40으로 요청해 두었습니다', '추가 제작 중입니다')
    # 포트폴리오는 본인이 내는 문서: 작업 기록용 "소유자 확정" 표현을 본인 입장으로
    s = re.sub(r'\s*\((?:Claude 제안, )?(?:2026-)?12-21 소유자 (?:확정|결정)\)', '', s)
    s = re.sub(r', (?:2026-)?12-21 소유자 확정\)', ')', s)
    s = re.sub(r'\n기분·상황은 2026-12-21 소유자 확정[^\n]*\n', '\n', s)
    for a, b in [('AI가 만든 것 (소유자 검토)', 'AI와 함께 만든 것 (직접 검토)'), ('소유자가 정한 것', '직접 정한 것'),
                 ('→ 소유자 그대로 확정', '→ 그대로 확정'), ('→ 소유자 확정', '→ 직접 확정'), ('→ 소유자 결정', '→ 직접 결정'),
                 ('소유자가 직접 겪은 불편', '직접 겪은 불편'), (' (이미 확정된 것)', ''), ('확정 카피 선택', '카피 선택'), ('기준컷(GPT 버전) 선택', '기준 이미지 선택'),
                 ('`Main` + 라인별 `Promo_Still` · `Promo_SlowSupper` · `Promo_Afterglow`', '배너 + 라인별 STILL · SLOW SUPPER · AFTERGLOW'),
                 ('모회사 `Main` + 브랜드별 6', '모회사 1 + 브랜드별 6')]:
        s = s.replace(a, b)
    s = re.sub(r'[ \t]+\|', ' |', s)
    s = re.sub(r'(?m)^((?![-|>\s]).+)\n(?=- )', r'\1\n\n', s)  # python-markdown needs a blank line before a list
    s = re.sub(r'\( *\)', '', s)
    return s


def drop_cols(h, names=('파일', '위치')):
    """Remove table columns whose header is one of names."""
    def fix(table):
        heads = re.findall(r'<th[^>]*>(.*?)</th>', table, re.S)
        idx = [i for i, t in enumerate(heads) if t.strip() in names]
        if not idx:
            return table
        def row(m):
            cells = re.findall(r'(<t[hd][^>]*>.*?</t[hd]>)', m.group(1), re.S)
            return '<tr>' + ''.join(c for i, c in enumerate(cells) if i not in idx) + '</tr>'
        return re.sub(r'<tr>(.*?)</tr>', row, table, flags=re.S)
    return re.sub(r'<table>.*?</table>', lambda m: fix(m.group(0)), h, flags=re.S)


def case_html(md_file):
    raw = open(p('docs', 'portfolio', md_file), encoding='utf-8').read()
    h = markdown.markdown(clean_md(raw), extensions=['tables'])
    h = drop_cols(h)
    h = h.replace('<table>', '<div class="tw"><table>').replace('</table>', '</table></div>')
    h = h.replace('<blockquote>', '<aside class="note">').replace('</blockquote>', '</aside>')
    h = h.replace('<code>', '<span class="ph">').replace('</code>', '</span>')
    h = h.replace('<a href="http', '<a target="_blank" rel="noopener" href="http')
    return h


# ───────── cases ─────────
def nocturne():
    ex = grid(3, *[fig(FB('nocturne', n), 'n_' + n, c, 720) for n, c in [
        ('Promo_RedNoelGin', 'A1 RED NOEL GIN'), ('Promo_MidnightFizz', 'A2 MIDNIGHT FIZZ'), ('Promo_FelizNoche', 'A3 FELIZ NOCHE'),
        ('Promo_SnowRiot', 'B1 SNOW RIOT'), ('Promo_GlowWine', 'B2 GLOW WINE'), ('Promo_Stacvore', 'B3 STACVORE')]])
    cards = grid(4, *[fig(FB('nocturne', 'Card_0%d' % i), 'n_card%d' % i, c, 540) for i, c in
                      [(1, '카드뉴스 1 · 표지'), (2, '2 · 대담한 기분 (A면)'), (3, '3 · 고요한 기분 (B면)'), (4, '4 · 슬로건')]])
    pages = grid(2, tall(FB('nocturne', 'Landing'), 'n_landing', '랜딩 · 6종 라인업 (1920)', 960),
                 tall(FB('nocturne', 'Detail_Stacvore'), 'n_stacvore', '상세페이지 · STACVORE (860)'))
    return dict(
        key='nocturne', no='01', role='브랜드 기획', name='NOCTURNE & CO.', sub='주류 하우스 · 6개 브랜드',
        lead='Pour the mood. Play the moment.', lead_ko='기분을 따르고, 순간을 연주하세요.',
        hero=fig(FB('nocturne', 'Main'), 'n_main', '모회사 배너', 1080, cls='hero sq'),
        text=case_html('NOCTURNE_brand_case.md'),
        works=('<h3>트랙리스트 배너 6</h3>' + ex + '<h3>카드뉴스 4장</h3>' + cards +
               '<h3>랜딩 · 상세페이지</h3>' + pages + '<h3>광고영상 60초</h3>' +
               video('nocturne', '60초 16:9 · "Every mood has its own song." → "Pour the mood. Play the moment."'))
    )


def muon():
    insta = grid(5, *[fig(CARD('2_홈리빙_MUON', '0%d_m%d' % (i, i)), 'm_insta%d' % i, c, 540) for i, c in
                      [(1, '1 · 표지'), (2, '2 · 전: 형광등 아래'), (3, '3 · 후: 조명 하나로'), (4, '4'), (5, '5')]])
    # owner 2026-12-28: four spaces like the homepage (top row before, bottom row after)
    spaces = [('m20_studio', 'm', '원룸 · 저녁 9시'), ('m25_living', 'm_living', '거실 · 소파 옆'),
              ('m26_dining', 'm_dining', '식탁 · 둘이 먹는 저녁'), ('m27_bedroom', 'm_bedroom', '침실 · 잠들기 전')]
    life = grid(4, *([fig(p('assets', 'muon', f + '_before.jpg'), n + '_before', '전 · ' + c, 600) for f, n, c in spaces]
                     + [fig(p('assets', 'muon', f + '_after.jpg'), n + '_after', '후 · ' + c, 600) for f, n, c in spaces]))
    WB = lambda n: p('exports', 'banners_web', '2_홈리빙_MUON', '1x1_square_1080', n + '.jpg')
    # WARM WEEK는 12-23 'Make room for warmth.'로 교체(소유자) → STILL 배너도 넣음. 상세·랜딩은 계속 웹 화면을 씀
    banners = grid(3, fig(WB('01_still'), 'm_b_still', 'STILL · 첫 구매 상품', 600),
                   fig(WB('02_supper'), 'm_b_supper', 'SLOW SUPPER', 600), fig(WB('03_afterglow'), 'm_b_afterglow', 'AFTERGLOW', 600))
    pages = grid(3, tall(os.path.join(SRC, 'muon_Detail_Still.png'), 'm_still', '상세 · STILL (첫 구매 상품)'),
                 tall(os.path.join(SRC, 'muon_web_supper.png'), 'm_supper', '상세 · SLOW SUPPER (반응형 웹)', 960),
                 tall(os.path.join(SRC, 'muon_web_home.png'), 'm_home', '홈페이지 (반응형 웹)', 960))
    return dict(
        key='muon', no='02', role='마케팅 기획', name='MUON', sub='무온 · 無溫 · 홈리빙 3개 라인',
        lead='Make room for warmth.', lead_ko='온기가 머물 자리를 만들어요.',
        hero=fig(p('assets', 'muon', 'm20_studio_after.jpg'), 'm_hero', '원룸, 조명 하나로 — 생활 장면', 1400, cls='hero'),
        text=case_html('MUON_marketing_case.md'),
        works=('<h3>발견 · 인스타그램 카드뉴스 "원룸, 조명 하나로"</h3>' + insta +
               '<h3>생활 장면 전후</h3>' + life + '<h3>배너</h3>' + banners +
               '<h3>구매 · 상세페이지와 홈페이지</h3>' + pages + '<h3>광고영상 60초</h3>' +
               video('muon', '60초 16:9 · 노을 진 거실 → AFTERGLOW → SLOW SUPPER → STILL → "Make room for warmth."'))
    )


def ranok():
    s = lambda n: os.path.join(SRC, 'ranok_%s.png' % n)
    pc = (fig(s('pc_hero'), 'r_pc_hero', '첫 화면 · 직접 예약 혜택(노천 자쿠지·브런치 바구니 무료)과 어디서나 보이는 카카오톡 상담 버튼', 1440) +
          fig(s('pc_compare'), 'r_pc_compare', '불편 1 "방 차이를 모르겠다" → 독채 비교표 + 인원별 추천', 1440) +
          fig(s('pc_faq'), 'r_pc_faq', '불편 2 "바로 상담이 안 된다" → 자주 묻는 질문 8개 + 카카오톡 채널 상담', 1440) +
          fig(s('pc_reserve'), 'r_pc_reserve', '목표 "사이트에서 예약까지" → 날짜 → 인원 → 총액 → 무료 혜택 → 바로 예약', 1440))
    mob = grid(3, fig(s('m_compare'), 'r_m_compare', '모바일 · 비교·추천', 600, 1500),
               fig(s('m_faq'), 'r_m_faq', '모바일 · FAQ', 600, 1500),
               fig(s('m_reserve'), 'r_m_reserve', '모바일 · 예약', 600, 1500))
    cards = grid(3, *[fig(FB('ranok', 'Card_0%d' % i), 'r_card%d' % i, '카드뉴스 %d' % i, 600) for i in (1, 2, 3)])
    pages = grid(2, tall(FB('ranok', 'Landing'), 'r_landing', '랜딩 · 시간대 전환 06:00 → 22:00 (1920)', 960),
                 tall(FB('ranok', 'Detail_Ranok'), 'r_detail', '상세페이지 · 독채 3동'))
    return dict(
        key='ranok', no='03', role='웹·서비스 기획', name='RANOK', sub='라녹 · 바다 앞 독채 숙소',
        lead='Sea air. Open horizon. Rolling waves. Nowhere to be.', lead_ko='바다향. 탁 트인 수평선. 일렁이는 파도. 서둘러 갈 곳은 없어요.',
        hero=fig(s('pc_hero'), 'r_hero', '홈페이지 첫 화면', 1440, cls='hero'),
        text=case_html('RANOK_service_case.md'),
        works=('<h3>홈페이지 — 불편별 해결 화면 (PC 1440)</h3>' + pc + '<h3>모바일 390</h3>' + mob +
               '<h3>카드뉴스 "바다 앞 숙소에서 아무것도 안 하는 법"</h3>' + cards +
               '<h3>랜딩 · 상세페이지</h3>' + pages + '<h3>광고영상 60초</h3>' +
               video('ranok', '60초 16:9 · 06:00 → 22:00, 파도 소리와 빛의 변화'))
    )


CSS = r'''
:root{--ink:#16151A;--mute:#6B6760;--line:#E4E0D8;--paper:#FBFAF7}
*{box-sizing:border-box}
html{-webkit-text-size-adjust:100%;scroll-behavior:smooth}
body{margin:0;background:var(--paper);color:var(--ink);font:16px/1.75 'Noto Sans KR',system-ui,sans-serif;word-break:keep-all;overflow-wrap:break-word}
img{display:block;max-width:100%;height:auto}
a{color:inherit}
.w{max-width:1120px;margin:0 auto;padding:0 clamp(20px,5vw,48px)}
.tx{max-width:780px}
nav.top{position:sticky;top:0;z-index:5;background:rgba(251,250,247,.92);backdrop-filter:blur(8px);border-bottom:1px solid var(--line)}
nav.top .w{display:flex;gap:24px;align-items:center;height:52px;font-size:13px;letter-spacing:.04em;overflow-x:auto}
nav.top b{font-weight:600;margin-right:auto;white-space:nowrap}
nav.top a{text-decoration:none;color:var(--mute);white-space:nowrap}
nav.top a:hover{color:var(--ink)}
@media(max-width:600px){nav.top .w{gap:14px;font-size:12px;letter-spacing:.02em}}
@media(max-width:370px){nav.top b{display:none}nav.top .w{justify-content:space-between}}
.cover{min-height:88vh;display:flex;flex-direction:column;justify-content:center;padding:80px 0}
.eyebrow{font-size:12px;letter-spacing:.24em;color:var(--mute);text-transform:uppercase}
.cover h1{font:400 clamp(44px,8vw,96px)/1.02 'Playfair Display',serif;margin:18px 0 22px;letter-spacing:-.01em}
.cover h1 span{display:block;font:300 clamp(18px,2.4vw,26px)/1.5 'Noto Serif KR',serif;margin-top:14px;letter-spacing:0}
.who{color:var(--mute);margin:0}
.idx{display:grid;grid-template-columns:repeat(3,1fr);gap:20px;margin-top:56px}
.idx a{text-decoration:none;display:block;border-top:1px solid var(--ink);padding-top:14px}
.idx img{aspect-ratio:4/3;object-fit:cover;width:100%;margin-top:14px}
.idx .n{font-size:12px;letter-spacing:.2em;color:var(--mute)}
.idx h2{font:400 26px/1.2 'Noto Serif KR',serif;margin:6px 0 2px}
.idx p{margin:0;color:var(--mute);font-size:14px}
.disc{margin-top:40px;font-size:13px;color:var(--mute);border-left:2px solid var(--line);padding-left:14px}
section.case{padding:96px 0 40px;border-top:1px solid var(--line)}
.head .n{font-size:12px;letter-spacing:.24em;color:var(--accent)}
.head h2{font:400 clamp(40px,6vw,72px)/1.05 var(--display);margin:10px 0 6px;color:var(--ink)}
.head .sub{color:var(--mute);margin:0}
.head blockquote{margin:28px 0 0;font:400 clamp(20px,2.4vw,28px)/1.35 var(--display);color:var(--accent)}
.head blockquote small{display:block;font:300 15px/1.6 'Noto Sans KR',sans-serif;color:var(--mute);margin-top:6px}
figure{margin:0}
figure.hero{margin:40px 0 8px}
figure.hero img{width:100%;max-height:640px;object-fit:cover}
figure.hero.sq img{max-width:640px;max-height:none}
figcaption{font-size:13px;color:var(--mute);margin-top:8px;line-height:1.5}
.hint{opacity:.7}
.body{margin-top:48px}
.body h2{font:500 22px/1.4 'Noto Serif KR',serif;margin:56px 0 14px;padding-top:14px;border-top:1px solid var(--line)}
.body h3,.works h3{font:600 15px/1.5 'Noto Sans KR',sans-serif;margin:32px 0 12px;letter-spacing:.02em}
.body p,.body li{color:#2C2A27}
.body ul{padding-left:20px}
.body strong{font-weight:600}
.note{margin:0 0 8px;padding:14px 18px;background:#F1EEE7;font-size:14px;color:#4A4741}
.note p{margin:4px 0}
.tw{overflow-x:auto;margin:16px 0 8px;-webkit-overflow-scrolling:touch}
table{border-collapse:collapse;width:100%;font-size:14px;line-height:1.55;min-width:520px}
th,td{text-align:left;vertical-align:top;padding:10px 12px;border-bottom:1px solid var(--line)}
th{font-weight:600;font-size:13px;color:var(--mute);border-bottom-color:var(--ink)}
.ph{font:500 12px/1 'Noto Sans KR',sans-serif;background:#ECE8DF;color:#6B6760;padding:3px 6px;border-radius:3px;white-space:nowrap}
.works{margin-top:72px;padding-top:24px;border-top:2px solid var(--ink)}
.works>h2{font:400 clamp(28px,3.6vw,40px)/1.2 var(--display);margin:0 0 8px}
.grid{display:grid;gap:14px}
.g2{grid-template-columns:repeat(2,1fr)}.g3{grid-template-columns:repeat(3,1fr)}.g4{grid-template-columns:repeat(4,1fr)}.g5{grid-template-columns:repeat(5,1fr)}
.works>figure{margin-bottom:22px}
.tall .frame{height:min(78vh,760px);overflow-y:auto;border:1px solid var(--line);background:#fff}
.tall .frame img{width:100%}
.video video{width:100%;height:auto;background:#000;display:block}
.video .poster{display:none}
footer{padding:72px 0 96px;color:var(--mute);font-size:13px;border-top:1px solid var(--line)}
#nocturne{--accent:#8C6A3A;--display:'Playfair Display','Noto Serif KR',serif}
#muon{--accent:#9A5B36;--display:'Cormorant Garamond','Noto Serif KR',serif}
#ranok{--accent:#2F4A55;--display:'Marcellus','Noto Serif KR',serif}
@media(max-width:820px){.idx{grid-template-columns:1fr}.g3,.g4,.g5{grid-template-columns:repeat(2,1fr)}}
@media(max-width:480px){.g2,.g3,.g4,.g5{grid-template-columns:1fr}.tall .frame{height:70vh}}
@media print{
  @page{size:A4;margin:14mm 13mm}
  body{background:#fff;font-size:10.5pt;line-height:1.65}
  nav.top,.hint{display:none}
  .w{max-width:none;padding:0}
  .cover{min-height:auto;padding:40mm 0 0;break-after:page}
  .idx{gap:10px}
  section.case{padding:0;border:0;break-before:page}
  .head h2{font-size:40pt}
  figure.hero img{max-height:110mm}
  figure.hero.sq img{max-width:110mm}
  .body h2{break-after:avoid;margin-top:28px}
  table{min-width:0;font-size:9pt}
  th,td{padding:6px 8px}
  tr,figure,.note{break-inside:avoid}
  .works{break-before:page;margin-top:0}
  .tall .frame{height:150mm;overflow:hidden}
  .idx{grid-template-columns:repeat(3,1fr)}.idx h2{font-size:15pt}.g2{grid-template-columns:repeat(2,1fr)}.g3{grid-template-columns:repeat(3,1fr)}
  .g4{grid-template-columns:repeat(4,1fr)}.g5{grid-template-columns:repeat(5,1fr)}
  .grid{gap:8px}.works>figure{margin-bottom:10px}figcaption{font-size:8pt;margin-top:4px}
  .video video{display:none}.video .poster{display:block;width:100%}
  .works h3{break-after:avoid;margin:18px 0 8px}
  footer{padding:24px 0 0}
  a{text-decoration:none}
}
'''

FONTS = ('<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>'
         '<link href="https://fonts.googleapis.com/css2?family=Noto+Sans+KR:wght@300;400;500;600&family=Noto+Serif+KR:wght@300;400;500'
         '&family=Playfair+Display:wght@400&family=Cormorant+Garamond:wght@400&family=Marcellus&display=swap" rel="stylesheet">')


def build():
    if os.path.isdir(IMG):
        shutil.rmtree(IMG)
    os.makedirs(IMG)
    cases = [nocturne(), muon(), ranok()]
    idx = ''.join('<a href="#%s"><span class="n">%s · %s</span><h2>%s</h2><p>%s</p>%s</a>'
                  % (c['key'], c['no'], c['role'], c['name'], c['sub'],
                     re.sub(r'<figcaption>.*?</figcaption>', '', c['hero']).replace('class="hero sq"', '').replace('class="hero"', ''))
                  for c in cases)
    # short labels so all three fit at 390 px (role minus the trailing 기획)
    nav = ''.join('<a href="#%s">%s %s</a>' % (c['key'], c['no'], c['role'].replace(' 기획', '')) for c in cases)
    secs = ''.join(
        '<section class="case" id="%(key)s"><div class="w">'
        '<div class="head"><span class="n">CASE %(no)s · %(role)s</span><h2>%(name)s</h2><p class="sub">%(sub)s</p>'
        '<blockquote>%(lead)s<small>%(lead_ko)s</small></blockquote></div>%(hero)s'
        '<div class="body tx">%(text)s</div>'
        '<div class="works"><h2>결과물</h2>%(works)s</div></div></section>' % c for c in cases)
    page = ('<!doctype html>\n<html lang="ko">\n<head>\n<meta charset="utf-8">\n'
            '<meta name="viewport" content="width=device-width,initial-scale=1">\n'
            '<title>브랜드 포트폴리오 — 브랜드 · 마케팅 · 웹·서비스 기획</title>\n'
            '<meta name="description" content="가상 브랜드 세 개로 만든 기획 사례 3편: NOCTURNE & CO. 브랜드 기획, MUON 마케팅 기획, RANOK 웹·서비스 기획.">\n'
            '%s\n<style>%s</style>\n</head>\n<body>\n'
            '<nav class="top"><div class="w"><b>BRAND PORTFOLIO</b>%s</div></nav>\n'
            '<header class="cover"><div class="w">'
            '<span class="eyebrow">브랜드 기획 · 마케팅 기획 · 웹·서비스 기획</span>'
            '<h1>Brand Portfolio<span>브랜드 포트폴리오 — 세 브랜드, 세 가지 기획</span></h1>'
            '<p class="who"><span class="ph">[이름]</span> · <span class="ph">[연락처]</span></p>'
            '<div class="idx">%s</div>'
            '<p class="disc">세 브랜드는 모두 포트폴리오용 <strong>가상 브랜드</strong>이며 실제 판매·예약 실적은 없습니다. '
            '가격·용량 등 제품 정보는 비슷한 실제 상품을 기준으로 정했습니다. 사진은 AI로 생성한 이미지이고, 일부 장면은 코드로 그린 일러스트입니다. '
            '기획 방향과 카피는 직접 정했고, 제작 과정의 AI 협업 범위는 각 사례의 "진행 방식"에 적었습니다.<br>'
            '※ 과도한 음주는 건강에 해로우며, 임신 중 음주는 태아의 건강을 해칠 수 있습니다.</p>'
            '</div></header>\n%s\n'
            '<footer><div class="w">브랜드 포트폴리오 · <span class="ph">[이름]</span> · <span class="ph">[연락처]</span> — '
            '모든 브랜드·제품은 포트폴리오용 가상 브랜드입니다.</div></footer>\n</body>\n</html>\n'
            % (FONTS, CSS, nav, idx, secs))
    with open(os.path.join(OUT, 'index.html'), 'w', encoding='utf-8') as f:
        f.write(page)
    size = sum(os.path.getsize(os.path.join(IMG, x)) for x in os.listdir(IMG))
    print('portfolio/index.html · img %d files %.1fMB' % (len(os.listdir(IMG)), size / 1e6))


if __name__ == '__main__':
    build()
