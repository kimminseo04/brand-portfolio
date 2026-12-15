"""Copy-paste sheet for Google Flow (video) and Google Flow Music: one numbered block per paste, in order.
Writes an artifact page (content only) and a plain-text version."""
import html, json


def esc(s):
    return html.escape(s or '', quote=True)


def steps(films, ref_image, music):
    out = [dict(kind='ref', title='인물 참조 이미지 (한 번만)', where='Flow → 이미지 만들기',
                files='없음', note='만든 이미지를 저장해 두세요. “인물 참조” 표시가 있는 컷에서 Ingredients로 함께 넣어요.', text=ref_image)]
    for f in films:
        for s in f['shots']:
            if not s['flow']:
                continue
            if s['frame']:
                mode, files = 'Flow → Frames to Video · 16:9 · 8초', s['id'] + '.jpg'
            elif s['person']:
                mode, files = 'Flow → Ingredients to Video · 16:9 · 8초', '인물 참조 이미지'
            else:
                mode, files = 'Flow → Text to Video · 16:9 · 8초', '없음'
            out.append(dict(kind='shot', film=f['name'], key=f['key'], id=s['id'], title='%s · %s' % (s['id'], s['what']),
                            where=mode, files=files, note='', text=s['prompt']))
        out.append(dict(kind='music', film=f['name'], key=f['key'], id='음악', title='%s 배경음악 60초' % f['name'],
                        where='Flow Music (Lyria) → 새 곡 · 60초 · 보컬 없음', files='없음', note='', text=music[f['key']]))
    return out


CSS = """
/* VOICE work: a paste-along checklist, one block per paste
   IDEA a numbered cue sheet: big step number, what to open, what to attach, the text to paste
   PICTURE the step list itself, with a progress bar on top
   COLOUR white paper, black ink, one blue for copy actions, green for done
   TYPE IBM Plex Sans KR + IBM Plex Mono for the prompts
   LAYOUT one column, max 860px, sticky progress bar */
:root{color-scheme:light dark;--bg:light-dark(#fff,#141416);--ink:light-dark(#141416,#ECEBE6);--mute:light-dark(#5F5D58,#A5A39D);--line:light-dark(#E2DFD8,#323238);--soft:light-dark(#F5F4F0,#1C1C20);--blue:#2F6FDB;--ok:#1E9E5A}
:root[data-theme=light]{color-scheme:light}:root[data-theme=dark]{color-scheme:dark}
*{box-sizing:border-box;min-width:0}
body{background:var(--bg);color:var(--ink);font:16px/1.6 'IBM Plex Sans KR',system-ui,sans-serif;overflow-x:clip;word-break:keep-all;overflow-wrap:break-word}
.w{max-width:860px;margin-inline:auto;padding-left:max(5vw,16px,env(safe-area-inset-left,0px));padding-right:max(5vw,16px,env(safe-area-inset-right,0px))}
h1{font-size:clamp(28px,4vw,38px);line-height:1.2;letter-spacing:-.02em;margin:32px 0 8px;text-wrap:balance}
.lede{color:var(--mute);text-wrap:pretty}
.how{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:10px;margin:18px 0 8px}
.how div{background:var(--soft);padding:12px 14px;font-size:14px}
.how b{display:block}
.bar{position:sticky;top:env(safe-area-inset-top,0px);z-index:5;background:var(--bg);padding:12px 0;border-bottom:1px solid var(--line);display:flex;align-items:center;gap:12px}
body::before{content:"";position:fixed;left:0;right:0;top:0;height:env(safe-area-inset-top,0px);background:var(--bg);z-index:6}
.bar .track{flex:1;height:8px;background:var(--soft);overflow:hidden}
.bar .fill{height:100%;width:0;background:var(--ok);transition:width .3s}
.bar span{font:500 14px 'IBM Plex Mono',monospace;white-space:nowrap}
.bar button{font:inherit;font-size:13px;border:1px solid var(--line);background:none;color:var(--mute);padding:6px 10px;cursor:pointer}
.film{margin:34px 0 6px;font-size:22px;letter-spacing:-.01em;padding-top:14px;border-top:2px solid var(--ink)}
.step{display:grid;grid-template-columns:56px minmax(0,1fr);gap:0 14px;padding:18px 0;border-bottom:1px solid var(--line)}
.step .no{font:600 22px 'IBM Plex Mono',monospace;color:var(--mute);padding-top:2px}
.step.done .no{color:var(--ok)}
.step.done{opacity:.6}
.step h3{margin:0;font-size:17px;line-height:1.4}
.kv{display:grid;grid-template-columns:auto 1fr;gap:2px 12px;font-size:14px;margin:8px 0}
.kv dt{color:var(--mute);white-space:nowrap}
.kv dd{margin:0;font-weight:500}
.step pre{white-space:pre-wrap;font:13px/1.55 'IBM Plex Mono',monospace;background:var(--soft);padding:12px;margin:6px 0 10px;overflow-wrap:anywhere;max-height:220px;overflow:auto}
.row{display:flex;flex-wrap:wrap;gap:8px;align-items:center}
.row button{font:inherit;font-size:14px;min-height:40px;padding:8px 14px;border:1px solid var(--line);background:none;color:var(--ink);cursor:pointer}
.row .cp{background:var(--blue);border-color:var(--blue);color:#fff}
.row .dn[aria-pressed=true]{background:var(--ok);border-color:var(--ok);color:#fff}
.tag{font-size:11px;font-weight:600;border:1px solid var(--line);padding:1px 7px;border-radius:999px;margin-left:6px;color:var(--mute);vertical-align:middle}
.end{background:var(--soft);padding:18px 20px;margin:30px 0 50px}
.end b{display:block;font-size:17px;margin-bottom:4px}
@media(max-width:640px){.how{grid-template-columns:minmax(0,1fr)}.step{grid-template-columns:40px minmax(0,1fr)}.step .no{font-size:17px}}
"""

JS = r"""
const steps = [...document.querySelectorAll('.step')];
let done = {};
try { done = JSON.parse(localStorage.getItem('flowPasteDone') || '{}'); } catch (e) {}
const paint = () => { let n = 0; steps.forEach(s => { const d = !!done[s.id]; if (d) n++; s.classList.toggle('done', d); s.querySelector('.dn').setAttribute('aria-pressed', d); s.querySelector('.dn').textContent = d ? '완료' : '완료 표시'; });
  document.getElementById('cnt').textContent = n + ' / ' + steps.length; document.getElementById('fill').style.width = (100 * n / steps.length) + '%'; };
const save = () => { try { localStorage.setItem('flowPasteDone', JSON.stringify(done)); } catch (e) {} };
document.addEventListener('click', async e => {
  const cp = e.target.closest('.cp');
  if (cp) { const t = cp.closest('.step').querySelector('pre').textContent;
    try { await navigator.clipboard.writeText(t); cp.textContent = '복사했어요'; } catch (err) { cp.textContent = '글을 길게 눌러 복사해 주세요'; }
    setTimeout(() => { cp.textContent = '복사'; }, 1600); return; }
  const dn = e.target.closest('.dn');
  if (dn) { const id = dn.closest('.step').id; done[id] = !done[id]; save(); paint(); return; }
  if (e.target.id === 'reset') { done = {}; save(); paint(); }
});
paint();
"""


def write(films, ref_image, music, page_path, txt_path):
    st = steps(films, ref_image, music)
    blocks, cur, lines = '', None, ['구글 Flow 붙여넣기 순서 — 위에서부터 하나씩', '']
    for i, s in enumerate(st, 1):
        film = s.get('film', '준비')
        if film != cur:
            blocks += '<h2 class="film">%s</h2>' % esc(film)
            lines += ['', '==== %s ====' % film]
            cur = film
        tag = ' <span class="tag">인물 참조</span>' if s['files'] == '인물 참조 이미지' else ''
        blocks += ('<section class="step" id="st-%d"><div class="no">%02d</div><div><h3>%s%s</h3>'
                   '<dl class="kv"><dt>열 곳</dt><dd>%s</dd><dt>올릴 파일</dt><dd>%s</dd>%s</dl>'
                   '<pre>%s</pre><div class="row"><button type="button" class="cp">복사</button><button type="button" class="dn" aria-pressed="false">완료 표시</button></div></div></section>') % (
            i, i, esc(s['title']), tag, esc(s['where']), esc(s['files']), ('<dt>참고</dt><dd>%s</dd>' % esc(s['note'])) if s['note'] else '', esc(s['text']))
        lines += ['', '[%02d] %s' % (i, s['title']), '열 곳: ' + s['where'], '올릴 파일: ' + s['files']] + (['참고: ' + s['note']] if s['note'] else []) + ['붙여넣기:', s['text']]
    lines += ['', '다 만들면: 다운로드한 영상·음악 파일을 Claude 채팅에 그대로 첨부 (파일 이름은 바꾸지 않아도 됨, 순서대로만).']
    page = ('<title>Flow 붙여넣기 시트</title>\n'
            '<meta name="claude:search" content="광고영상 3편을 구글 Flow와 Flow Music으로 만들기 위해 위에서부터 차례로 붙여넣는 번호 목록입니다. 단계마다 열 곳, 올릴 파일, 붙여넣을 글과 복사 버튼, 완료 표시가 있고 위에 진행 막대가 있습니다. 큐 시트, 체크리스트와 비슷합니다.">\n'
            '<meta name="claude:viewport-fit-sides" content="cover">\n'
            '<link rel="preconnect" href="https://fonts.googleapis.com"><link href="https://fonts.googleapis.com/css2?family=IBM+Plex+Sans+KR:wght@400;500;600&family=IBM+Plex+Mono:wght@400;500;600&display=swap" rel="stylesheet">\n'
            '<style>%s</style>\n<div class="w"><h1>Flow 붙여넣기 시트</h1>'
            '<p class="lede">위에서부터 순서대로, 적힌 곳을 열고 파일을 올린 뒤 “복사”한 글을 붙여넣기만 하면 돼요. 설정·문구·음악은 모두 정해 뒀어요.</p>'
            '<div class="how"><div><b>영상 %d개</b>Flow에서 만들어요. 시작 프레임은 보내드린 zip(v3) 안에 컷 번호 이름으로 있어요.</div>'
            '<div><b>음악 3곡</b>Flow Music에서 만들어요. 영상 클립에는 음악이 들어가지 않게 해 뒀어요.</div>'
            '<div><b>끝나면</b>다운로드한 파일을 채팅에 그대로 첨부해 주세요. 나머지 편집은 Claude가 해요.</div></div></div>'
            '<div class="bar w"><div class="track"><div class="fill" id="fill"></div></div><span id="cnt"></span><button type="button" id="reset">처음부터</button></div>'
            '<main class="w">%s<div class="end"><b>다 만들었으면</b>다운로드한 영상과 음악 파일을 Claude 채팅에 그대로 첨부해 주세요. 파일 이름은 바꾸지 않아도 돼요. Claude가 레터박스, 색 보정, 필름 그레인, 자막, 엔드 카드, 경고 문구, 15초 세로 컷까지 붙여 완성해요.</div></main>'
            '<script>\n{\n%s\n}\n</script>\n') % (CSS, len([s for s in st if s['kind'] == 'shot']), blocks, JS)
    with open(page_path if page_path else '/dev/null', 'w', encoding='utf-8') as fh:
        fh.write(page)
    with open(txt_path, 'w', encoding='utf-8') as fh:
        fh.write('\n'.join(lines) + '\n')
