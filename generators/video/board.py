"""Renders the shared storyboard board (an artifact page: content only, no doctype). Shot status and notes are kept in
the artifact's db (collection "shots", one document per shot id: {status, note}); without db it still renders."""
import json, html

ACC = {'nocturne': ('#0B0B0C', '#B08D57'), 'muon': ('#E7E3DB', '#8C4F2C'), 'ranok': ('#0A0F12', '#E7B070')}

CSS = """
/* VOICE work: a shared storyboard sheet for an ad shoot, owner + Claude
   IDEA a film storyboard pad: numbered 16:9 panels with timecodes, a 60-second timeline strip on top
   PICTURE the timeline strip of each film, segments sized by duration and coloured by status; the panels themselves
   COLOUR paper white, ink black, status colours (grey waiting, blue made, green chosen, red redo), each film's brand colour as a band
   TYPE IBM Plex Sans KR + IBM Plex Mono for timecodes
   LAYOUT laptop: panels 3 across; 720px: 2; phone: 1 */
:root{color-scheme:light dark;--bg:light-dark(#F6F5F2,#151517);--paper:light-dark(#fff,#1D1D20);--ink:light-dark(#151517,#ECEBE6);--mute:light-dark(#62605B,#A5A39D);--line:light-dark(#DDDAD3,#34343A);
--wait:light-dark(#B9B6AE,#5C5B58);--made:#2F6FDB;--ok:#1E9E5A;--redo:#D2343A}
:root[data-theme=light]{color-scheme:light}:root[data-theme=dark]{color-scheme:dark}
*{box-sizing:border-box;min-width:0}
body{background:var(--bg);color:var(--ink);font:16px/1.55 'IBM Plex Sans KR',system-ui,sans-serif;overflow-x:clip;word-break:keep-all;overflow-wrap:break-word}
.g{padding-left:max(4vw,16px,env(safe-area-inset-left,0px));padding-right:max(4vw,16px,env(safe-area-inset-right,0px))}
.in{max-width:1280px;margin-inline:auto}
h1,h2,h3,p{margin:0}
h1,h2{text-wrap:balance}
p,dd{text-wrap:pretty}
header.top{padding-block:28px 10px}
h1{font-size:clamp(28px,3.6vw,40px);letter-spacing:-.02em;line-height:1.15}
.lede{color:var(--mute);margin-top:8px;max-width:70ch}
.flow{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:10px;margin-top:20px}
.flow div{background:var(--paper);border:1px solid var(--line);padding:12px 14px;font-size:14px}
.flow b{display:block;font-size:15px;margin-bottom:2px}
.flow span{color:var(--mute)}
nav.tabs{position:sticky;top:env(safe-area-inset-top,0px);z-index:5;background:var(--bg);display:flex;gap:6px;padding-block:14px;border-bottom:1px solid var(--line);overflow-x:auto}
body::before{content:"";position:fixed;left:0;right:0;top:0;height:env(safe-area-inset-top,0px);background:var(--bg);z-index:6}
nav.tabs a{flex:none;text-decoration:none;color:var(--ink);border:1px solid var(--line);padding:9px 16px;border-radius:999px;font-size:15px}
nav.tabs a[aria-current=page]{background:var(--ink);color:var(--bg);border-color:var(--ink)}
nav.tabs .sum{margin-left:auto;align-self:center;font-size:14px;color:var(--mute);white-space:nowrap;padding-left:12px}
.film{padding-block:22px 64px}
.band{display:grid;grid-template-columns:minmax(0,1fr) auto;gap:8px 24px;align-items:end;padding:20px 22px;background:var(--fb);color:var(--ff)}
.band h2{font-size:clamp(24px,3vw,34px);letter-spacing:-.01em}
.band p{opacity:.85;font-size:15px}
.band .cnt{font:500 14px 'IBM Plex Mono',monospace;white-space:nowrap}
.tl{display:flex;height:46px;margin-top:14px;border:1px solid var(--line);background:var(--paper)}
.tl a{display:flex;flex-direction:column;justify-content:center;padding:0 6px;border-right:1px solid var(--bg);text-decoration:none;color:#fff;font:500 12px/1.2 'IBM Plex Mono',monospace;overflow:hidden;white-space:nowrap}
.tl a small{opacity:.8;font-size:11px}
.axis{display:flex;justify-content:space-between;font:12px 'IBM Plex Mono',monospace;color:var(--mute);margin-top:4px}
.ana{display:grid;grid-template-columns:minmax(0,1.3fr) minmax(0,1fr);gap:18px;margin-top:16px}
.ana>div{background:var(--paper);border:1px solid var(--line);padding:16px 18px}
.ana h3{font-size:15px;margin-bottom:8px}
.ana ol,.ana ul{margin:0;padding-left:1.2em;display:flex;flex-direction:column;gap:8px;font-size:14px}
.ana li b{font-weight:600}
.ana li span{color:var(--mute)}
.ana a{color:var(--made);font-size:13px;white-space:nowrap}
@media(max-width:900px){.ana{grid-template-columns:minmax(0,1fr)}}
.log{font-size:17px;line-height:1.6;margin-top:10px;max-width:72ch;opacity:.95}
.spec{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:10px;margin-top:14px}
.spec div{background:var(--paper);border:1px solid var(--line);padding:12px 14px;font-size:14px}
.spec b{display:block;font-size:12px;letter-spacing:.08em;color:var(--mute);margin-bottom:4px}
.acts{display:flex;margin-top:14px;font-size:12px;font-weight:600}
.acts span{border-left:2px solid var(--ink);padding:2px 6px;white-space:nowrap;overflow:hidden}
.who{display:inline-block;font-size:11px;font-weight:600;border:1px solid var(--line);padding:1px 7px;border-radius:999px;margin-left:6px;vertical-align:middle;color:var(--mute)}
@media(max-width:900px){.spec{grid-template-columns:minmax(0,1fr)}}
.short{margin-top:14px;font-size:14px;color:var(--mute)}
.short b{color:var(--ink);font-weight:600}
.grid{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:18px;margin-top:22px}
.shot{background:var(--paper);border:1px solid var(--line);display:flex;flex-direction:column;scroll-margin-top:80px}
.fr{position:relative;aspect-ratio:16/9;background:#111;overflow:hidden}
.fr img{width:100%;height:100%;object-fit:cover;display:block}
.fr .tc{position:absolute;left:8px;top:8px;background:rgba(0,0,0,.72);color:#fff;font:500 12px 'IBM Plex Mono',monospace;padding:4px 8px}
.fr .st{position:absolute;right:8px;top:8px;color:#fff;font-size:12px;font-weight:600;padding:4px 9px;border-radius:999px;background:var(--wait)}
.fr .cap{position:absolute;left:0;right:0;bottom:0;padding:18px 12px 10px;background:linear-gradient(0deg,rgba(0,0,0,.75),transparent);color:#fff;font-size:13px;line-height:1.35;text-align:center}
.fr.t2v,.fr.end{display:grid;place-content:center;text-align:center;color:#ddd;padding:14px;gap:6px}
.fr.t2v{background:repeating-linear-gradient(135deg,#1b1b1e 0 12px,#222226 12px 24px)}
.fr.end{background:var(--fb);color:var(--ff)}
.fr.end b{font-size:20px;letter-spacing:.04em}
.fr.end small{font-size:11px;opacity:.7;max-width:36ch}
.bd{padding:14px 14px 16px;display:flex;flex-direction:column;gap:9px;flex:1}
.bd h3{font-size:16px;line-height:1.4}
.meta{display:grid;grid-template-columns:auto 1fr;gap:3px 10px;font-size:13px}
.meta dt{color:var(--mute);white-space:nowrap}
.meta dd{margin:0}
details.pr summary{cursor:pointer;font-size:13px;font-weight:600;color:var(--made);list-style:none;padding:4px 0}
details.pr summary::-webkit-details-marker{display:none}
.pr pre{white-space:pre-wrap;font:12.5px/1.5 'IBM Plex Mono',monospace;background:var(--bg);border:1px solid var(--line);padding:10px;margin:6px 0;word-break:normal;overflow-wrap:anywhere}
.btn{font:inherit;font-size:13px;border:1px solid var(--line);background:none;color:var(--ink);padding:7px 12px;cursor:pointer;min-height:36px}
.btn:hover{border-color:var(--ink)}
.seg{display:flex;flex-wrap:wrap;gap:5px;margin-top:auto;padding-top:6px}
.seg button{font:inherit;font-size:13px;border:1px solid var(--line);background:none;color:var(--ink);padding:6px 10px;border-radius:999px;cursor:pointer;min-height:34px}
.seg button[aria-pressed=true]{color:#fff;border-color:transparent}
.seg button[data-s=wait][aria-pressed=true]{background:var(--wait)}
.seg button[data-s=made][aria-pressed=true]{background:var(--made)}
.seg button[data-s=ok][aria-pressed=true]{background:var(--ok)}
.seg button[data-s=redo][aria-pressed=true]{background:var(--redo)}
.note{font:inherit;font-size:14px;width:100%;min-height:58px;padding:8px;border:1px solid var(--line);background:var(--bg);color:var(--ink);resize:vertical}
.msg{font-size:13px;color:var(--mute);min-height:1.2em}
.live{font-size:13px;color:var(--mute);padding-top:6px}
footer{color:var(--mute);font-size:13px;padding-block:10px 40px}
@media(max-width:980px){.grid{grid-template-columns:repeat(2,minmax(0,1fr))}.flow{grid-template-columns:repeat(2,minmax(0,1fr))}}
@media(max-width:600px){.grid,.flow{grid-template-columns:minmax(0,1fr)}.band{grid-template-columns:minmax(0,1fr)}.tl a span,.tl a small{display:none}.acts{font-size:11px}}
"""

JS = r"""
const FILMS = JSON.parse(document.getElementById('data').textContent);
const LAB = {wait: '대기', made: '생성함', ok: '채택', redo: '다시'};
const COL = {wait: 'var(--wait)', made: 'var(--made)', ok: 'var(--ok)', redo: 'var(--redo)'};
let state = {};
const all = FILMS.flatMap(f => f.shots.filter(s => s.flow).map(s => s.id));
const paint = () => {
  document.querySelectorAll('[data-shot]').forEach(el => {
    const id = el.dataset.shot, st = (state[id] && state[id].status) || 'wait';
    el.querySelectorAll('.seg button').forEach(b => b.setAttribute('aria-pressed', b.dataset.s === st));
    const pill = el.querySelector('.st'); if (pill) { pill.textContent = LAB[st]; pill.style.background = COL[st]; }
    const ta = el.querySelector('.note'); if (ta && document.activeElement !== ta) ta.value = (state[id] && state[id].note) || '';
  });
  document.querySelectorAll('.tl a[data-id]').forEach(a => { const st = (state[a.dataset.id] && state[a.dataset.id].status) || 'wait'; a.style.background = a.dataset.end ? 'var(--ink)' : COL[st]; });
  FILMS.forEach(f => { const ids = f.shots.filter(s => s.flow).map(s => s.id); const ok = ids.filter(i => state[i] && state[i].status === 'ok').length;
    const c = document.getElementById('cnt-' + f.key); if (c) c.textContent = 'Flow 컷 ' + ok + ' / ' + ids.length + ' 채택'; });
  const ok = all.filter(i => state[i] && state[i].status === 'ok').length;
  document.getElementById('sum').textContent = '전체 ' + ok + ' / ' + all.length + ' 채택';
};
const show = () => { const k = (location.hash || '#nocturne').slice(1); const key = FILMS.some(f => f.key === k) ? k : 'nocturne';
  document.querySelectorAll('.film').forEach(s => { s.hidden = s.id !== key; });
  document.querySelectorAll('nav.tabs a').forEach(a => a.setAttribute('aria-current', a.getAttribute('href') === '#' + key ? 'page' : 'false')); };
addEventListener('hashchange', show); show(); paint();
document.addEventListener('click', async e => {
  const cp = e.target.closest('[data-copy]');
  if (cp) { const pre = cp.closest('details').querySelector('pre');
    try { await navigator.clipboard.writeText(pre.textContent); cp.textContent = '복사했어요'; } catch (err) { cp.textContent = '길게 눌러 직접 복사해 주세요'; }
    setTimeout(() => { cp.textContent = '프롬프트 복사'; }, 1800); return; }
  const tl = e.target.closest('.tl a[data-id]');
  if (tl) { e.preventDefault(); document.getElementById('shot-' + tl.dataset.id).scrollIntoView({behavior: 'smooth', block: 'start'}); }
});
(async () => {
  const live = document.getElementById('live');
  const db = window.claude && window.claude.use ? await window.claude.use('db').catch(() => null) : null;
  if (!db) { live.textContent = '상태 저장을 쓸 수 없는 화면이에요. 진행 상황은 채팅으로 알려 주세요.'; document.querySelectorAll('.seg button,.note').forEach(x => x.disabled = true); return; }
  live.textContent = '진행 상황을 불러오는 중…';
  const col = db.collection('shots');
  const timer = setTimeout(() => { live.textContent = '저장소에 아직 연결되지 않았어요. 잠시 뒤 다시 확인해 주세요.'; }, 10000);
  col.onSnapshot(snap => { if (!snap.metadata || !snap.metadata.fromCache) { clearTimeout(timer); live.textContent = '상태와 메모는 이 보드를 여는 사람과 Claude가 함께 봐요.'; }
    const next = {}; snap.docs.forEach(d => { next[d.id] = d.data(); }); state = next; paint(); },
    err => { clearTimeout(timer); live.textContent = '진행 상황을 불러오지 못했어요 (' + (err && err.code || 'error') + ').'; });
  const save = async (id, patch, msgEl) => {
    const cur = state[id] || {}; const body = {status: cur.status || 'wait', note: cur.note || '', ...patch, updated: Date.now()};
    state[id] = body; paint();
    try { await col.doc(id).set(body); if (msgEl) msgEl.textContent = '저장했어요'; }
    catch (err) { if (msgEl) msgEl.textContent = err && err.code === 'permission_denied' ? '보기 전용이라 저장할 수 없어요' : '저장하지 못했어요'; }
  };
  document.addEventListener('click', e => { const b = e.target.closest('.seg button'); if (!b) return; const card = b.closest('[data-shot]');
    save(card.dataset.shot, {status: b.dataset.s}, card.querySelector('.msg')); });
  document.addEventListener('change', e => { const ta = e.target.closest('.note'); if (!ta) return; const card = ta.closest('[data-shot]');
    const id = card.dataset.shot; if (((state[id] && state[id].note) || '') === ta.value) return; save(id, {note: ta.value.slice(0, 2000)}, card.querySelector('.msg')); });
})();
"""


def esc(s):
    return html.escape(s or '', quote=True)


def tc(s):
    return '%d:%02d' % (s // 60, s % 60)


def write(films, path):
    tabs = ''.join('<a href="#%s">%s</a>' % (f['key'], esc(f['name'])) for f in films)
    secs = ''
    for f in films:
        fb, ac = ACC[f['key']]
        ff = '#ECEBE6' if f['key'] != 'muon' else '#2A2825'
        acts = ''.join('<span style="flex:%d">%s</span>' % (b - a, esc(n)) for n, a, b in f['acts'])
        tl = ''.join('<a href="#shot-%s" data-id="%s"%s style="flex:%d"><span>%s</span><small>%s</small></a>' % (
            s['id'], s['id'], ' data-end="1"' if not s['flow'] else '', s['end'] - s['start'], s['id'], tc(s['start'])) for s in f['shots'])
        cards = ''
        for s in f['shots']:
            cap = ''
            if s['en'] or s['ko']:
                cap = '<p class="cap">%s%s%s</p>' % (esc(s['en']), '<br>' if s['en'] and s['ko'] else '', esc(s['ko']))
            tcs = '%s · %s · %s–%s' % (s['id'], esc(s['act']), tc(s['start']), tc(s['end']))
            if s['frame'] == 'END':
                fr = ('<div class="fr end"><b>%s</b><span>%s</span><span>%s</span><small>%s</small><span class="tc">%s</span></div>' % (
                    esc(f['name']), esc(s['en']), esc(s['ko']), esc(f['notice']), tcs))
            elif s['frame']:
                fr = '<div class="fr"><img src="frames/%s.jpg" alt="%s 시작 프레임" loading="lazy"><span class="tc">%s</span><span class="st">대기</span>%s</div>' % (
                    s['id'], s['id'], tcs, cap)
            else:
                fr = '<div class="fr t2v"><b style="color:#fff">텍스트로 생성</b><span style="font-size:13px">%s</span><span class="tc">%s</span><span class="st">대기</span>%s</div>' % (
                    '인물 참조 이미지 + 프롬프트' if s['person'] else '시작 프레임 없이 프롬프트만', tcs, cap)
            body = '<h3>%s%s</h3><dl class="meta"><dt>샷·카메라</dt><dd>%s</dd><dt>전환</dt><dd>%s</dd><dt>소리</dt><dd>%s</dd>%s</dl>' % (
                esc(s['what']), '<span class="who">인물</span>' if s['person'] else '', esc(s['camera']), esc(s['trans']), esc(s['sound']),
                ('<dt>시작 프레임</dt><dd>%s.jpg</dd>' % s['id']) if s['frame'] and s['frame'] != 'END' else '')
            if s['flow']:
                body += ('<details class="pr"><summary>Flow 프롬프트 보기</summary><pre>%s</pre><button class="btn" type="button" data-copy>프롬프트 복사</button></details>'
                         '<div class="seg" role="group" aria-label="%s 상태">%s</div>'
                         '<textarea class="note" id="note-%s" aria-label="%s 메모" placeholder="메모: 마음에 든 버전, 고칠 점, 파일 이름"></textarea><p class="msg" role="status"></p>') % (
                    esc(s['prompt']), s['id'], ''.join('<button type="button" data-s="%s" aria-pressed="false">%s</button>' % kv for kv in
                                                     [('wait', '대기'), ('made', '생성함'), ('ok', '채택'), ('redo', '다시')]), s['id'], s['id'])
            else:
                body += '<p style="font-size:13px;color:var(--mute)">Flow 생성 없음 — Claude가 편집 단계에서 만들어요.</p>'
            cards += '<article class="shot" id="shot-%s"%s>%s<div class="bd">%s</div></article>' % (
                s['id'], (' data-shot="%s"' % s['id']) if s['flow'] else '', fr, body)
        ana = ('<div class="ana"><div><h3>참고한 영화·광고 문법</h3><ol>%s</ol></div><div><h3>룩 · 소리</h3><ul><li><b>룩</b><br><span>%s</span></li><li><b>사운드 흐름</b><br><span>%s</span></li><li><b>음악</b><br><span>%s</span></li></ul></div></div>' % (
            ''.join('<li><b>%s</b><br><span>%s</span></li>' % (esc(a), esc(b)) for a, b in f['refs']), esc(f['look']), esc(f['sound']), esc(f['bgm'])))
        short = ' → '.join('<b>%s</b> %ss' % (a, b) for a, b in f['short'])
        n_flow = len([s for s in f['shots'] if s['flow']])
        secs += ('<section class="film g" id="%s" style="--fb:%s;--ff:%s"><div class="in">'
                 '<div class="band"><div><h2>%s — %s</h2><p class="log">%s</p><p style="margin-top:8px">%s · Flow %d컷</p></div><span class="cnt" id="cnt-%s"></span></div>'
                 '<div class="acts">%s</div><div class="tl" aria-label="60초 타임라인">%s</div><div class="axis"><span>0:00</span><span>0:15</span><span>0:30</span><span>0:45</span><span>1:00</span></div>'
                 '%s<p class="short">15초 세로 숏컷: %s</p><div class="grid">%s</div></div></section>') % (
            f['key'], fb, ff, esc(f['name']), esc(f['title']), esc(f['logline']), esc(f['tone']), n_flow, f['key'], acts, tl, ana, short, cards)
    data = json.dumps(films, ensure_ascii=False).replace('<', '\\u003c')
    page = ('<title>광고영상 스토리보드</title>\n'
            '<meta name="claude:search" content="세 가상 브랜드(NOCTURNE & CO. 주류, MUON 홈리빙, RANOK 숙소)의 시네마틱 60초 광고영상 스토리보드입니다. 3막 구성과 로그라인, 룩, 컷마다 16:9 시작 프레임·샷 크기·전환·자막·소리·구글 Flow 프롬프트가 있고, 컷별 진행 상태와 메모를 함께 기록합니다. 영화 콘티, 촬영 보드와 비슷합니다.">\n'
            '<meta name="claude:viewport-fit-sides" content="cover">\n'
            '<link rel="preconnect" href="https://fonts.googleapis.com"><link href="https://fonts.googleapis.com/css2?family=IBM+Plex+Sans+KR:wght@400;500;600;700&family=IBM+Plex+Mono:wght@400;500&display=swap" rel="stylesheet">\n'
            '<style>%s</style>\n'
            '<header class="top g"><div class="in"><h1>광고영상 스토리보드 · 시네마틱 60초 3편</h1>'
            '<p class="lede">세 편 모두 3막 구성의 짧은 영화로 짰어요. 얼굴이 나오지 않는 주인공, 영화 렌즈·화면비, 매치컷과 사운드 브리지로 이어요. 컷마다 구글 Flow에 넣을 시작 프레임과 프롬프트가 있어요.</p>'
            '<div class="flow"><div><b>0 · 인물 참조 만들기</b><span>Flow에서 이미지로 주인공 뒷모습 1장(짧은 검은 머리, 크림색 리넨 셔츠)을 만들어 Ingredients에 저장해요.</span></div>'
            '<div><b>1 · 프레임·프롬프트</b><span>Frames to Video(16:9, 8초)에 시작 프레임을 올리고 “프롬프트 복사”로 붙여넣어요. “인물” 컷은 참조 이미지도 함께 넣어요.</span></div>'
            '<div><b>2 · 상태·메모</b><span>마음에 들면 “채택”, 아니면 “다시”와 고칠 점을 적어요. Claude가 이 보드를 읽고 프롬프트를 고쳐요.</span></div>'
            '<div><b>3 · Claude 편집</b><span>채택한 클립에 레터박스, 색 보정, 필름 그레인, 자막, 엔드 카드, 경고 문구를 입히고 15초 세로 컷까지 만들어요.</span></div></div>'
            '<p class="live" id="live"></p></div></header>'
            '<nav class="tabs g" aria-label="영상"><div class="in" style="display:flex;gap:6px;width:100%%">%s<span class="sum" id="sum"></span></div></nav>'
            '%s<footer class="g"><div class="in">자막은 모두 확정된 문구만 썼어요. 주류 영상에는 사람이 나와도 마시는 장면은 없고, 엔드 카드에 경고 문구를 넣어요. 포트폴리오용 가상 브랜드입니다.</div></footer>'
            '<script type="application/json" id="data">%s</script>\n<script>\n{\n%s\n}\n</script>\n') % (CSS, tabs, secs, data, JS)
    with open(path, 'w', encoding='utf-8') as fh:
        fh.write(page)
