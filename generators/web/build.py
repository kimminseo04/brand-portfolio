"""Responsive web build: writes web/ (card news per topic + three brand websites + hub page).

    python3 generators/web/build.py      # then: node tools/export_web_cards.js  (PNG card news into exports/cards_web/)
"""
import os, sys, shutil
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import WEB, doc, img
import cards, banners, nocturne, muon, ranok

HUB_CSS = """
/* VOICE work: a portfolio index of three web builds
   IDEA a contact sheet: one row per topic, each with its site, product page and card news
   PICTURE a photo per topic from that brand
   COLOUR white ground, near-black ink, each row tinted with its brand colour
   TYPE Noto Sans KR
   LAYOUT laptop: rows of photo + links; phone: stacked */
:root{color-scheme:light}
body{background:#fff;color:#141414;font:16px/1.6 'Noto Sans KR',system-ui,sans-serif}
header{padding-block:40px 20px}
h1{font-size:clamp(30px,4vw,44px);margin:0;letter-spacing:-.02em}
header p{color:#555;margin:8px 0 0;max-width:64ch}
.row{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1.2fr);gap:0;margin-bottom:22px;border:1px solid #e3e3e3}
.row .ph{min-height:300px;position:relative}
.row .ph img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}
.row .tx{padding:28px;display:flex;flex-direction:column;gap:14px;background:var(--t);color:var(--f)}
.row h2{margin:0;font-size:26px}
.row h2 small{font-weight:400;opacity:.75;font-size:16px;margin-left:8px}
.row p{margin:0;opacity:.85}
.links{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:10px;margin-top:auto}
.links a{display:flex;flex-direction:column;gap:2px;border:1px solid color-mix(in srgb,var(--f) 35%,transparent);padding:12px 14px;text-decoration:none;color:var(--f)}
.links a b{font-size:16px}
.links a span{font-size:13px;opacity:.75}
.links a:hover{background:var(--f);color:var(--t)}
footer{color:#666;font-size:13px;padding-block:10px 40px}
@media(max-width:800px){.row{grid-template-columns:minmax(0,1fr)}.row .ph{min-height:220px}.links{grid-template-columns:minmax(0,1fr)}}
"""

ROWS = [('주류', 'NOCTURNE &amp; CO.', 'nocturne', 'n00_main_hero', '#0B0B0C', '#EDE6DA', '여섯 가지 술을 앨범의 A면·B면처럼 소개하는 주류 하우스.',
         [('nocturne/index.html', '홈페이지', '라인업 · 선언문 · 트랙 리스트'), ('nocturne/stacvore.html', '상세페이지', 'STACVORE 제품 페이지'), ('cards/nocturne.html', '카드뉴스 4장', '피드 · 정사각 · 스토리 · 웹'), ('banners/nocturne.html', '배너 6장', '정사각 · 가로형 · 스토리')]),
        ('홈리빙', 'MUON 無溫', 'muon', 'm01_hero_still_life', '#E7E3DB', '#2A2825', '불빛 하나, 그릇 하나, 향 하나. 비워서 따뜻한 홈리빙.',
         [('muon/index.html', '홈페이지', '첫 화면 연출 · 컬렉션 · 이야기'), ('muon/slow-supper.html', '상세페이지', 'SLOW SUPPER · 세트 구성 계산'), ('cards/muon.html', '카드뉴스 3장', '피드 · 정사각 · 스토리 · 웹'), ('banners/muon.html', '배너 3장', '정사각 · 가로형 · 스토리')]),
        ('숙소', 'RANOK 라녹', 'ranok', 'r00_main_bluehour', '#0A0F12', '#ECE8DF', '서귀포 남원 바닷가, 돌담 안의 오션뷰 독채 세 동.',
         [('ranok/index.html', '홈페이지', '공간 · 객실 · 오시는 길 · 예약'), ('ranok/villa.html', '상세페이지', '객실 3동 · 탭으로 전환'), ('cards/ranok.html', '카드뉴스 3장', '피드 · 정사각 · 스토리 · 웹'), ('banners/ranok.html', '배너 1장', '정사각 · 가로형 · 스토리')])]


def hub():
    rows = ''.join(('<section class="row" style="--t:%s;--f:%s"><div class="ph">%s</div><div class="tx"><h2>%s<small>%s</small></h2><p>%s</p>'
                    '<nav class="links">%s</nav></div></section>') % (
        t, f, img(b, ph, nm + ' 대표 사진', sizes='(min-width:800px) 45vw, 100vw').replace('../img/', 'img/'), topic, nm, d,
        ''.join('<a href="%s"><b>%s</b><span>%s</span></a>' % l for l in links)) for topic, nm, b, ph, t, f, d, links in ROWS)
    body = ('<main class="g"><div class="in"><header><h1>브랜드 포트폴리오 · 반응형 웹</h1>'
            '<p>주제별로 홈페이지, 상세페이지, 카드뉴스, 배너를 묶었어요. 모든 페이지는 휴대폰부터 큰 화면까지 맞춰 바뀝니다.</p></header>%s'
            '<footer>세 브랜드 모두 포트폴리오용 가상 브랜드입니다. 제품·숙소 정보는 비슷한 실제 상품을 참고했습니다.</footer></div></main>') % rows
    path = doc('index.html', '브랜드 포트폴리오 · 반응형 웹', 'NOCTURNE & CO. · MUON · RANOK 반응형 홈페이지와 카드뉴스',
               'family=Noto+Sans+KR:wght@400;700', HUB_CSS, body)
    return path


def main():
    if os.path.isdir(os.path.join(WEB, 'img')):
        shutil.rmtree(os.path.join(WEB, 'img'))
    cards.build(); banners.build(); nocturne.build(); muon.build(); ranok.build(); hub()
    print('wrote web/ (hub, 3 sites x 2 pages, 3 card news pages)')


if __name__ == '__main__':
    main()
