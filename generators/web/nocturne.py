"""NOCTURNE & CO. responsive website: web/nocturne/index.html (home, from the landing) and
web/nocturne/stacvore.html (product page, from the STACVORE detail page)."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'common'))
from common import doc, img, NOTICE_LIQ, svg_file
from facts import LIQUOR
from cards import NPROD

FONTS = ('family=Noto+Sans+KR:wght@400;500;700;900&family=Noto+Serif+KR:wght@300;400&family=Anton&family=Bebas+Neue'
         '&family=Abril+Fatface&family=Archivo+Black&family=Cinzel:wght@400;600&family=Cormorant+Garamond:ital,wght@0,400;1,400'
         '&family=Playfair+Display:ital,wght@0,400;0,600;1,400')

LOGO = ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><rect width="64" height="64" rx="12" fill="#0B0B0C"/>'
        '<circle cx="32" cy="32" r="20" fill="none" stroke="#B08D57" stroke-width="2.5"/><circle cx="32" cy="32" r="4" fill="#B08D57"/>'
        '<path d="M32 12a20 20 0 0 1 0 40" fill="#B08D57" opacity=".35"/></svg>')

CSS = """
/* VOICE occasion: a record label's night-time house for six spirits
   IDEA an LP: side A bold moods, side B quiet moods, each bottle a numbered track
   PICTURE full-bleed hero photograph of a poured glass; bottles as track cards
   COLOUR black #0B0B0C ground, ivory ink, brass gold; each bottle keeps its own label colour
   TYPE Playfair Display + Noto Sans KR; each brand's own display face on its name
   LAYOUT laptop: hero full width, tracks 3 across, manifesto 2 columns; phone: one column */
:root{--bg:#0B0B0C;--ink:#EDE6DA;--gold:#B08D57;--mute:#A49C90;--line:#2A2A2E;--card:#141416;color-scheme:dark}
body{background:var(--bg);color:var(--ink);font:16px/1.65 'Noto Sans KR',system-ui,sans-serif}
body::before{content:"";position:fixed;left:0;right:0;top:0;height:env(safe-area-inset-top,0px);background:var(--bg);z-index:21}
.hd{position:sticky;top:env(safe-area-inset-top,0px);z-index:20;background:rgba(11,11,12,.9);backdrop-filter:blur(8px);border-bottom:1px solid var(--line)}
.hd .in{display:flex;align-items:center;justify-content:space-between;gap:12px 24px;min-height:60px;flex-wrap:wrap;padding-block:8px}
.logo{font-family:'Playfair Display',serif;font-size:20px;letter-spacing:.06em;text-decoration:none;white-space:nowrap}
.hd nav{display:flex;gap:4px 20px;flex-wrap:wrap;font-size:14px;letter-spacing:.08em}
.hd nav a{text-decoration:none;opacity:.85;padding:8px 0}
.hd nav a:hover{opacity:1;color:var(--gold)}
.btn{display:inline-flex;align-items:center;gap:.5em;font:inherit;font-weight:500;border:1px solid var(--gold);color:var(--ink);background:none;padding:13px 22px;text-decoration:none;cursor:pointer;min-height:44px}
.btn.fill{background:var(--gold);color:#0B0B0C;border-color:var(--gold)}
.btn:hover{background:var(--ink);color:#0B0B0C;border-color:var(--ink)}
.eyebrow{font-size:13px;letter-spacing:.2em;color:var(--gold)}
h1,h2,h3{margin:0;font-weight:400}
p{margin:0}
.hero{position:relative;min-height:min(92svh,940px);display:grid;align-items:end}
.hero>img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;object-position:50% 40%}
.hero::after{content:"";position:absolute;inset:0;background:linear-gradient(180deg,rgba(11,11,12,.15),rgba(11,11,12,.1) 40%,rgba(11,11,12,.95))}
.hero .in{position:relative;z-index:1;padding-block:80px 64px;width:100%}
.hero h1{font-family:'Playfair Display',serif;font-size:clamp(44px,7.4vw,104px);line-height:1.02;letter-spacing:-.02em;max-width:12ch}
.hero h1 i{color:var(--gold)}
.hero .ko{font-size:clamp(17px,1.8vw,21px);margin-top:16px}
.hero .sub{color:var(--mute);margin-top:6px}
.hero .cta{display:flex;flex-wrap:wrap;gap:12px;margin-top:30px}
.sec{padding-block:clamp(64px,9vw,120px)}
.sh{display:flex;justify-content:space-between;align-items:end;gap:16px 40px;flex-wrap:wrap;margin-bottom:36px}
.sh h2{font-family:'Noto Serif KR',serif;font-size:clamp(30px,4vw,48px);line-height:1.2;letter-spacing:-.02em;margin-top:10px}
.sh p{color:var(--mute);max-width:46ch}
.sidelab{display:flex;align-items:baseline;gap:14px;margin:44px 0 18px;padding-top:18px;border-top:1px solid var(--line)}
.sidelab b{font-family:'Playfair Display',serif;font-style:italic;font-weight:400;font-size:26px;color:var(--gold)}
.sidelab span{color:var(--mute);font-size:15px}
.tracks{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:22px}
.tk{background:var(--card);border:1px solid var(--line);display:flex;flex-direction:column}
.tk .ph{aspect-ratio:1;overflow:hidden;position:relative}
.tk .ph img{width:100%;height:100%;object-fit:cover;transition:transform .6s}
.tk:hover .ph img{transform:scale(1.04)}
.tk .no{position:absolute;left:14px;top:14px;background:rgba(11,11,12,.8);font-size:13px;letter-spacing:.12em;padding:5px 10px}
.tk .bd{padding:20px 22px 24px;display:flex;flex-direction:column;gap:8px;flex:1}
.tk .kind{font-size:13px;color:var(--mute);letter-spacing:.06em}
.tk .nm{font-size:30px;line-height:1.1}
.tk .tag{align-self:flex-start;font-family:'Archivo Black',sans-serif;font-size:12px;padding:4px 9px;letter-spacing:.03em}
.tk .en{font-family:'Playfair Display',serif;font-style:italic;font-size:18px;line-height:1.35}
.tk .ko{color:var(--mute);font-size:15px}
.tk dl{display:grid;grid-template-columns:auto 1fr;gap:4px 14px;margin:10px 0 0;font-size:14px;border-top:1px solid var(--line);padding-top:12px}
.tk dt{color:var(--mute)}
.tk dd{margin:0}
.tk .ft{display:flex;justify-content:space-between;align-items:center;gap:10px;margin-top:auto;padding-top:14px}
.tk .pr{font-size:20px;font-weight:700;white-space:nowrap}
.tk .spec{font-size:14px;color:var(--mute);white-space:nowrap}
.tk a.more{font-size:14px;color:var(--gold);text-decoration:none;white-space:nowrap}
.mani{display:grid;grid-template-columns:minmax(0,1.1fr) minmax(0,1fr);gap:clamp(28px,5vw,72px);align-items:center}
.mani blockquote{margin:0;font-family:'Noto Serif KR',serif;font-size:clamp(26px,3.2vw,40px);line-height:1.45;letter-spacing:-.01em}
.mani .ph{aspect-ratio:16/9;overflow:hidden}
.mani .ph img{width:100%;height:100%;object-fit:cover}
.mani p{color:var(--mute);margin-top:22px;max-width:52ch}
.feat{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);background:#120E0B;border:1px solid #2b2119}
.feat .ph{min-height:420px;position:relative}
.feat .ph img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}
.feat .tx{padding:clamp(28px,5vw,64px);display:flex;flex-direction:column;gap:14px;justify-content:center}
.feat h3{font-family:Cinzel,serif;font-size:clamp(40px,5vw,64px);color:#C9A46A;letter-spacing:.06em;line-height:1}
.feat .q{font-family:'Playfair Display',serif;font-style:italic;font-size:24px}
.feat p.d{color:var(--mute)}
.tl{width:100%;border-collapse:collapse;font-size:15px}
.tl th,.tl td{text-align:left;padding:14px 10px;border-bottom:1px solid var(--line);white-space:nowrap}
.tl th{font-weight:500;color:var(--mute);font-size:13px;letter-spacing:.1em}
.tl td.n{white-space:nowrap;font-variant-numeric:tabular-nums}
.tl td:first-child{color:var(--gold);white-space:nowrap}
.scroll{overflow-x:auto}
.ft-site{border-top:1px solid var(--line);padding-block:48px calc(36px + env(safe-area-inset-bottom,0px));color:var(--mute);font-size:14px}
.ft-site .in{display:grid;grid-template-columns:minmax(0,1fr) auto;gap:20px 40px;align-items:start}
.ft-site .logo{color:var(--ink);font-size:24px}
.ft-site nav{display:flex;flex-direction:column;gap:6px}
.ft-site nav a{text-decoration:none}
.warn{grid-column:1/-1;border-top:1px solid var(--line);padding-top:18px;font-size:13px}
.gate{position:fixed;inset:0;z-index:50;background:rgba(5,5,6,.96);display:grid;place-items:center;padding:24px}
.gate .box{max-width:440px;text-align:center;display:flex;flex-direction:column;gap:16px;align-items:center}
.gate .logo{font-size:26px}
.gate h2{font-family:'Noto Serif KR',serif;font-size:26px}
.gate .row{display:flex;gap:10px}
.gate small{color:var(--mute);font-size:13px}
@media(max-width:900px){.tracks{grid-template-columns:repeat(2,minmax(0,1fr))}.mani,.feat{grid-template-columns:minmax(0,1fr)}.feat .ph{min-height:300px}}
@media(max-width:600px){.hero::after{background:linear-gradient(180deg,rgba(11,11,12,.15),rgba(11,11,12,.55) 38%,rgba(11,11,12,.97) 60%)}.hd .in{flex-wrap:nowrap;flex-direction:column;align-items:flex-start;gap:0}.hd nav{flex-wrap:nowrap;overflow-x:auto;width:100%;scrollbar-width:none}.hd nav a{white-space:nowrap;margin-right:16px}.tracks{grid-template-columns:minmax(0,1fr)}.hd nav{font-size:13px;gap:2px 14px}.ft-site .in{grid-template-columns:minmax(0,1fr)}}
"""

GATE_JS = """
const g = document.getElementById('gate');
let ok = false;
try { ok = sessionStorage.getItem('n_age') === '1'; } catch (e) {}
if (!ok) g.hidden = false;
document.getElementById('g-yes').onclick = () => { g.hidden = true; try { sessionStorage.setItem('n_age', '1'); } catch (e) {} };
document.getElementById('g-no').onclick = () => { document.getElementById('g-msg').hidden = false; };
"""

GATE = ('<div class="gate" id="gate" hidden role="dialog" aria-modal="true" aria-labelledby="g-t"><div class="box">'
        '<span class="logo">NOCTURNE &amp; CO.</span><h2 id="g-t">만 19세 이상이신가요?</h2>'
        '<p style="color:var(--mute)">이 사이트는 주류 정보를 담고 있어 성인만 볼 수 있어요.</p>'
        '<div class="row"><button class="btn fill" id="g-yes" type="button">네, 19세 이상이에요</button><button class="btn" id="g-no" type="button">아니요</button></div>'
        '<p id="g-msg" hidden>죄송해요. 만 19세 미만은 이용할 수 없어요.</p>'
        '<small>포트폴리오용 가상 브랜드입니다.</small></div></div>')


def header(home=True):
    p = '' if home else 'index.html'
    return ('<header class="hd g"><div class="in"><a class="logo" href="%s#top">NOCTURNE &amp; CO.</a><nav aria-label="메뉴">'
            '<a href="%s#lineup">LINE-UP 라인업</a><a href="%s#manifesto">MANIFESTO 선언문</a><a href="stacvore.html">STACVORE</a>'
            '<a href="../cards/nocturne.html">카드뉴스</a></nav></div></header>') % (p or 'index.html', p, p)


def footer():
    return ('<footer class="ft-site g"><div class="in"><div><a class="logo" href="index.html">NOCTURNE &amp; CO.</a>'
            '<p style="margin-top:10px">Pour the mood. Play the moment. — 기분을 따르고, 순간을 연주하세요.</p></div>'
            '<nav aria-label="바닥 메뉴"><a href="index.html#lineup">라인업</a><a href="index.html#manifesto">선언문</a><a href="stacvore.html">STACVORE</a><a href="../index.html">포트폴리오 홈</a></nav>'
            '<p class="warn">%s</p></div></footer>') % NOTICE_LIQ


ORDER = ['gin', 'fizz', 'feliz', 'snow', 'glow', 'stac']
PHOTO = {'gin': 'n02_gin', 'fizz': 'n03_fizz', 'feliz': 'n04_feliz', 'snow': 'n05_snow', 'glow': 'n06_glow', 'stac': 'n07_stac'}


def track(k):
    tr, nm, st, tag, tb, tf, en, ko, pk = NPROD[k]
    f = LIQUOR[k]
    no, kind = tr.split(' · ')
    more = '<a class="more" href="stacvore.html">자세히 보기 →</a>' if k == 'stac' else ''
    return ('<article class="tk"><div class="ph">%s<span class="no">TRACK %s</span></div><div class="bd">'
            '<span class="kind">%s · %s</span><h3 class="nm" style="%s">%s</h3><span class="tag" style="background:%s;color:%s">%s</span>'
            '<p class="en">%s</p><p class="ko">%s</p>'
            '<dl><dt>원재료</dt><dd>%s</dd><dt>추천 음용</dt><dd>%s</dd></dl>'
            '<div class="ft"><span><span class="pr">%s</span> <span class="spec">%s · %s</span></span>%s</div></div></article>') % (
        img('nocturne', PHOTO[k], nm + ' 병 사진', sizes='(min-width:900px) 400px, (min-width:600px) 45vw, 92vw'), no, kind, f['abv'],
        st, nm, tb, tf, tag, en, ko, f['ingr'], f['serve'], f['price'], f['abv'], f['vol'], more)


def home():
    rows = ''.join('<tr><td>%s</td><td>%s</td><td>%s</td><td class="n">%s</td><td class="n">%s</td><td class="n">%s</td></tr>' % (
        NPROD[k][0].split(' · ')[0], NPROD[k][1].upper(), NPROD[k][0].split(' · ')[1], LIQUOR[k]['abv'], LIQUOR[k]['vol'], LIQUOR[k]['price'])
        for k in ORDER)
    body = (GATE + header() +
            '<main id="top">'
            '<section class="hero">%s<div class="in g"><div class="in" style="padding:0">'
            '<p class="eyebrow">SIX MOODS · ONE HOUSE · 여섯 기분, 하나의 집</p>'
            '<h1>Pour the mood. <i>Play the moment.</i></h1>'
            '<p class="ko">기분을 따르고, 순간을 연주하세요.</p>'
            '<p class="sub">Every mood has its own song. — 모든 기분에는 저마다의 노래가 있어요.</p>'
            '<div class="cta"><a class="btn fill" href="#lineup">라인업 보기 →</a><a class="btn" href="stacvore.html">STACVORE 한정 출시</a></div></div></div></section>'
            '<section class="sec g" id="lineup"><div class="in"><div class="sh"><div><p class="eyebrow">LINE-UP · 라인업</p><h2>여섯 개의 술, 여섯 개의 곡</h2></div>'
            '<p>앨범처럼 두 면으로 나눴어요. A면은 짜릿하고 대담한 기분, B면은 고요하고 따뜻한 기분이에요.</p></div>'
            '<div class="sidelab"><b>Side A — bold moods</b><span>대담한 기분</span></div><div class="tracks">%s</div>'
            '<div class="sidelab"><b>Side B — quiet moods</b><span>고요한 기분</span></div><div class="tracks">%s</div></div></section>'
            '<section class="sec g" id="manifesto" style="background:#100F0E"><div class="in mani"><div><p class="eyebrow">MANIFESTO · 선언문</p>'
            '<blockquote style="margin-top:16px">술은 밤에만 마시는 게 아니라,<br>기분이 있는 순간마다 <span style="font-style:italic;color:#E7C58E">연주</span>하는 것.</blockquote>'
            '<p>NOCTURNE(야상곡)은 밤의 곡이지만, 서정적인 음악 그 자체를 뜻하기도 합니다. 우리는 기분마다 다른 곡을 한 잔에 담습니다.</p></div>'
            '<div class="ph">%s</div></div></section>'
            '<section class="sec g" id="stacvore"><div class="in"><p class="eyebrow" style="margin-bottom:14px">FEATURED · SIDE B · TRACK B3 · 추천 · B면 3번 트랙</p>'
            '<div class="feat"><div class="ph">%s</div><div class="tx"><h3>STACVORE</h3><p class="q">Pick a night. Any night.</p><p>아무 밤이나 골라 보세요.</p>'
            '<p class="d">게일어로 \'거대한 바위 기둥\'. 피트 연기, 바다 소금기, 다크 초콜릿. 따뜻하고, 느리고, 깊게 스모키하게.</p>'
            '<p><span style="font-size:22px;font-weight:700">%s</span> <span style="color:var(--mute)">· %s · %s · 10년 숙성</span></p>'
            '<div><a class="btn fill" href="stacvore.html">STACVORE 자세히 보기 →</a></div></div></div></div></section>'
            '<section class="sec g" style="padding-top:0"><div class="in"><div class="sh"><div><p class="eyebrow">TRACK LIST · 트랙 리스트</p><h2>한눈에 보는 여섯 곡</h2></div></div>'
            '<div class="scroll"><table class="tl"><thead><tr><th>트랙</th><th>이름</th><th>종류</th><th>도수</th><th>용량</th><th>가격</th></tr></thead><tbody>%s</tbody></table></div></div></section>'
            '</main>' + footer()) % (
        img('nocturne', 'n00_main_hero', '어두운 바 위에 놓인 NOCTURNE의 한 잔', eager=True),
        ''.join(track(k) for k in ORDER[:3]), ''.join(track(k) for k in ORDER[3:]),
        img('nocturne', 'n01_lineup', '여섯 병이 나란히 선 라인업', sizes='(min-width:900px) 560px, 92vw'),
        img('nocturne', 'n09_stac_glass', 'STACVORE 한 잔', sizes='(min-width:900px) 600px, 92vw'),
        LIQUOR['stac']['price'], LIQUOR['stac']['abv'], LIQUOR['stac']['vol'], rows)
    doc('nocturne/index.html', 'NOCTURNE & CO. — Pour the mood. Play the moment.',
        '기분마다 다른 곡을 한 잔에 담는 주류 하우스 NOCTURNE & CO.의 여섯 가지 라인업 (포트폴리오용 가상 브랜드).',
        FONTS, CSS, body, GATE_JS, scheme='dark', theme='#0B0B0C', icon='logo.svg')


DCSS = """
.ph-hero{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);border-bottom:1px solid var(--line)}
.ph-hero .ph{position:relative;min-height:min(86svh,860px)}
.ph-hero .ph img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}
.ph-hero .tx{padding:clamp(32px,5vw,72px) max(5vw,16px);display:flex;flex-direction:column;gap:14px;justify-content:center;background:#0D0B0A}
.ph-hero h1{font-family:Cinzel,serif;font-size:clamp(48px,6.4vw,92px);color:#C9A46A;letter-spacing:.06em;line-height:1}
.ph-hero .q{font-family:'Playfair Display',serif;font-style:italic;font-size:26px}
.info{display:grid;grid-template-columns:auto 1fr;gap:10px 22px;margin:8px 0 0;border-top:1px solid var(--line);padding-top:18px;font-size:15px}
.info dt{color:var(--mute);white-space:nowrap}
.info dd{margin:0}
.buy{display:flex;flex-wrap:wrap;align-items:center;gap:14px 22px;border-top:1px solid var(--line);padding-top:18px}
.buy .pr{font-size:32px;font-weight:700}
.buy small{color:var(--mute)}
.qty{display:inline-flex;align-items:center;border:1px solid var(--line)}
.qty button{font:inherit;width:44px;height:44px;background:none;border:0;color:var(--ink);cursor:pointer;font-size:18px}
.qty output{min-width:3ch;text-align:center}
.msg{color:var(--gold);font-size:14px;width:100%}
.chap{display:grid;grid-template-columns:minmax(0,.9fr) minmax(0,1.1fr);gap:clamp(28px,5vw,80px);align-items:center}
.chap .no{font-family:'Playfair Display',serif;font-size:15px;color:var(--gold);letter-spacing:.2em}
.chap h2{font-family:'Noto Serif KR',serif;font-size:clamp(28px,3.6vw,44px);margin:8px 0 18px;line-height:1.25}
.chap p{color:var(--mute);max-width:52ch}
.chap .ph{aspect-ratio:4/5;overflow:hidden}
.chap .ph img{width:100%;height:100%;object-fit:cover}
.big-q{position:relative;min-height:520px;display:grid;place-items:center;text-align:center;overflow:hidden}
.big-q img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;opacity:.55}
.big-q div{position:relative;padding:40px 16px}
.big-q p{font-family:'Playfair Display',serif;font-style:italic;font-size:clamp(34px,5vw,64px);line-height:1.15}
.big-q small{display:block;font-size:18px;margin-top:12px;font-style:normal}
.notes{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:22px}
.note{border-top:2px solid var(--gold);padding-top:18px}
.note b{font-family:'Playfair Display',serif;font-size:22px;font-weight:400;letter-spacing:.06em}
.note span{color:var(--mute);margin-left:8px;font-size:15px}
.note p{margin-top:12px;font-size:18px;font-family:'Noto Serif KR',serif}
.steps{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:22px}
.step{background:var(--card);border:1px solid var(--line);padding:26px;display:flex;flex-direction:column;gap:12px}
.step svg{width:100%;height:auto;max-width:220px;align-self:center;margin-block:6px 10px}
.step .rn{font-family:Cinzel,serif;color:var(--gold);font-size:24px}
.step h3{font-family:'Noto Serif KR',serif;font-size:22px}
.step p{color:var(--mute);font-size:15px}
.spec{width:100%;border-collapse:collapse;font-size:15px}
.spec th,.spec td{text-align:left;padding:15px 10px;border-bottom:1px solid var(--line);vertical-align:top}
.spec th{color:var(--mute);font-weight:400;width:30%;white-space:nowrap}
.others{display:grid;grid-template-columns:repeat(5,minmax(0,1fr));gap:14px}
.others a{display:flex;flex-direction:column;gap:8px;text-decoration:none;font-size:14px}
.others .ph{aspect-ratio:4/5;background:#fff;overflow:hidden}
.others .ph img{width:100%;height:100%;object-fit:contain;padding:6%}
@media(max-width:900px){.ph-hero,.chap{grid-template-columns:minmax(0,1fr)}.ph-hero .ph{min-height:62svh}.notes,.steps{grid-template-columns:minmax(0,1fr)}.others{grid-template-columns:repeat(3,minmax(0,1fr))}}
@media(max-width:600px){.others{grid-template-columns:repeat(2,minmax(0,1fr))}.spec th{width:auto}}
"""

# Craft step drawings (made for the web page; line art in brass on dark)
CRAFT_SVG = {
    'peat': ('<svg viewBox="0 0 220 150" aria-hidden="true" fill="none" stroke="#B08D57" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round">'
             '<path d="M30 130h160"/><path d="M60 130V70l50-30 50 30v60"/><path d="M85 130v-34h50v34"/><path d="M110 40V18"/>'
             '<path d="M104 14c-8-8 6-12-2-20M116 16c8-8-4-12 4-20" opacity=".7"/>'
             '<g fill="#B08D57" stroke="none" opacity=".85"><ellipse cx="95" cy="122" rx="8" ry="4"/><ellipse cx="112" cy="124" rx="9" ry="4"/><ellipse cx="127" cy="121" rx="7" ry="3.5"/></g>'
             '<path d="M92 112c4-8 10-8 12-16M114 114c4-6 2-12 8-16" stroke="#E8743B"/></svg>'),
    'still': ('<svg viewBox="0 0 220 150" aria-hidden="true" fill="none" stroke="#B08D57" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round">'
              '<path d="M30 132h160"/><path d="M62 132c-26 0-30-58 4-70 6-24 30-24 36 0 34 12 30 70 4 70z" fill="#8C4A1C" fill-opacity=".35"/>'
              '<path d="M84 40V24h30l60 30"/><path d="M174 54v40"/><path d="M168 94h12v22h-12z"/><path d="M150 132c4-12 30-12 34 0"/>'
              '<path d="M70 88c10 6 30 6 40 0" opacity=".6"/></svg>'),
    'cask': ('<svg viewBox="0 0 220 150" aria-hidden="true" fill="none" stroke="#B08D57" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round">'
             '<path d="M24 134h172"/><ellipse cx="66" cy="86" rx="20" ry="40" fill="#8C4A1C" fill-opacity=".35"/>'
             '<path d="M66 46h88c11 0 20 18 20 40s-9 40-20 40H66"/><path d="M100 46c6 12 6 68 0 80M134 46c6 12 6 68 0 80"/>'
             '<circle cx="66" cy="86" r="5" fill="#B08D57"/><path d="M180 30c8-4 16 0 20 6M184 20c10-4 20 2 24 10" opacity=".6"/></svg>'),
}


def stacvore():
    f = LIQUOR['stac']
    others = ''.join('<a href="index.html#lineup"><div class="ph">%s</div><span>%s</span></a>' % (
        img('nocturne', NPROD[k][8], NPROD[k][1] + ' 제품 사진', sizes='200px'), NPROD[k][1]) for k in ORDER[:5])
    body = (GATE + header(False) +
            '<main id="top"><section class="ph-hero"><div class="ph">%s</div><div class="tx">'
            '<p class="eyebrow">NOCTURNE &amp; CO. · SIDE B · TRACK B3 · B면 3번</p><h1>STACVORE</h1>'
            '<p>Single Malt Scotch Whisky · Aged 10 Years<br><span style="color:var(--mute)">싱글몰트 스카치 위스키 · 10년 숙성 · %s ABV · %s</span></p>'
            '<p class="q">Pick a night. Any night.</p><p style="margin-top:-8px">아무 밤이나 골라 보세요.</p>'
            '<dl class="info"><dt>도수 · 용량</dt><dd>%s · %s</dd><dt>숙성</dt><dd>10년 · 버번 캐스크</dd><dt>원재료</dt><dd>%s</dd><dt>추천 음용</dt><dd>%s</dd></dl>'
            '<div class="buy"><div><span class="pr">%s</span> <small>700ml 1병 · LIMITED RELEASE 한정 출시</small></div>'
            '<div class="qty" role="group" aria-label="수량"><button type="button" id="q-" aria-label="수량 줄이기">−</button><output id="qv">1</output><button type="button" id="q+" aria-label="수량 늘리기">+</button></div>'
            '<button class="btn fill" type="button" id="buy">구매하기 →</button><p class="msg" id="buymsg" role="status"></p></div></div></section>'
            '<section class="sec g"><div class="in chap"><div class="ph">%s</div><div><p class="no">01 · NAME 이름</p><h2>Stac + Mhòr</h2>'
            '<p>게일어로 \'바위 기둥\'과 \'거대한\'. 거친 파도를 맞으면서도 수백 년을 홀로 서 있는 바위 기둥처럼, 오래 견딘 시간만큼 묵직한 한 잔을 지향합니다.</p></div></div></section>'
            '<section class="big-q">%s<div><p>Warm, slow, and deeply smoky.<small>따뜻하고, 느리고, 깊게 스모키하게.</small></p></div></section>'
            '<section class="sec g"><div class="in"><div class="sh"><div><p class="eyebrow">02 · TASTING NOTES</p><h2>테이스팅 노트</h2></div></div><div class="notes">'
            '<div class="note"><b>NOSE</b><span>향</span><p>진한 피트 연기, 젖은 바위, 바다 소금기</p></div>'
            '<div class="note"><b>PALATE</b><span>맛</span><p>다크 초콜릿, 구운 오크, 은은한 단맛</p></div>'
            '<div class="note"><b>FINISH</b><span>여운</span><p>길게 남는 스모키한 여운, 따뜻하고 느리게</p></div></div></div></section>'
            '<section class="sec g" style="background:#100D0B"><div class="in"><div class="sh"><div><p class="eyebrow">03 · CRAFT</p><h2>만드는 법</h2></div></div><div class="steps">'
            '<div class="step">%s<span class="rn">I</span><h3>피트로 말리다</h3><p>보리를 가마에서 피트 연기로 말려 깊은 스모크 향을 입힙니다.</p></div>'
            '<div class="step">%s<span class="rn">II</span><h3>구리 증류기로 두 번</h3><p>구리 단식 증류기에서 두 번 증류해 묵직한 바디를 만듭니다.</p></div>'
            '<div class="step">%s<span class="rn">III</span><h3>버번 캐스크에서 10년</h3><p>바닷바람이 닿는 저장고의 버번 캐스크에서 10년, 천천히 호박색으로 익어갑니다.</p></div>'
            '</div></div></section>'
            '<section class="sec g"><div class="in chap"><div><p class="no">04 · SPEC 제품 정보</p><h2>STACVORE</h2>'
            '<div class="scroll"><table class="spec"><tbody><tr><th>종류</th><td>싱글몰트 스카치 위스키 (아일라 스타일)</td></tr><tr><th>숙성</th><td>10년 · 버번 캐스크</td></tr>'
            '<tr><th>도수</th><td>%s</td></tr><tr><th>용량</th><td>%s</td></tr><tr><th>가격</th><td>%s</td></tr><tr><th>원재료</th><td>%s</td></tr><tr><th>추천 음용법</th><td>%s</td></tr></tbody></table></div></div>'
            '<div class="ph">%s</div></div></section>'
            '<section class="sec g" style="padding-top:0"><div class="in"><div class="sh"><div><p class="eyebrow">SAME ALBUM · 같은 앨범의 다른 곡</p><h2>다른 기분도 들어 보세요</h2></div>'
            '<a class="btn" href="index.html#lineup">전체 라인업 →</a></div><div class="others">%s</div></div></section>'
            '</main>' + footer()) % (
        img('nocturne', 'n07_stac', 'STACVORE 병과 바위 기둥', eager=True, sizes='(min-width:900px) 50vw, 100vw'), f['abv'], f['vol'].upper(),
        f['abv'], f['vol'], f['ingr'], f['serve'], f['price'],
        img('nocturne', 'n13_stac_tube', 'STACVORE 케이스', sizes='(min-width:900px) 520px, 92vw'),
        img('nocturne', 'n10_splash', ''),
        CRAFT_SVG['peat'], CRAFT_SVG['still'], CRAFT_SVG['cask'],
        f['abv'], f['vol'], f['price'], f['ingr'], f['serve'],
        img('nocturne', 'n08_stac_charcoal', 'STACVORE 패키지 디테일', sizes='(min-width:900px) 600px, 92vw'), others)
    js = GATE_JS + """
let q = 1; const qv = document.getElementById('qv');
document.getElementById('q-').onclick = () => { q = Math.max(1, q - 1); qv.textContent = q; };
document.getElementById('q+').onclick = () => { q = Math.min(6, q + 1); qv.textContent = q; };
document.getElementById('buy').onclick = () => { document.getElementById('buymsg').textContent = 'STACVORE ' + q + '병 · ' + (105000 * q).toLocaleString('ko-KR') + '원 — 포트폴리오용 가상 상품이라 실제 구매는 되지 않아요.'; };
"""
    doc('nocturne/stacvore.html', 'STACVORE — NOCTURNE & CO.', '피트 연기와 바다 소금기, 10년 숙성 싱글몰트 STACVORE (포트폴리오용 가상 브랜드).',
        FONTS, CSS + DCSS, body, js, scheme='dark', theme='#0D0B0A', icon='logo.svg')


def build():
    svg_file('nocturne/logo.svg', LOGO)
    home(); stacvore()


if __name__ == '__main__':
    build()
