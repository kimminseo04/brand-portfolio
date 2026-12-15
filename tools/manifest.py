"""Write docs/MANIFEST.md: each artboard -> its preview (A: finished, with text) -> the photos it uses (B: photo only)."""
import glob, json, os, re

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
BRANDS = ['nocturne', 'muon', 'ranok']
ORIG = {'nocturne': '1_NOCTURNE', 'muon': '2_MUON', 'ranok': '3_RANOK'}  # folders of the original exports sent to GPT


def main():
    lines = ['# 납품 매핑 (시안 → A 완성본 → B 사진)', '',
             '- A: `preview/<brand>/<시안>.html` — 원본 시안과 같은 크기, 글자 포함 완성본',
             '- B: `assets/<brand>/…` — 글자 없는 사진 원본(라벨 무지). 한 시안이 여러 장을 쓰면 모두 적음',
             '- 원본 JPG: GPT에게 보낸 시안 내보내기(`GPT전달/<폴더>/<시안>.jpg`). 크기는 원본 JPG 픽셀 = 생성 보드 크기(`canvas.json`)로 일치 확인',
             '- B 사진: 장면 원본 사진(`assets/`). B 합성본: 시안과 같은 크기에서 글자만 뺀 이미지(`exports/B/`, `node tools/export_b.js . exports/B`)',
             '- 생성: `python3 tools/manifest.py` (preview를 다시 만든 뒤 실행)', '']
    total = 0
    for b in BRANDS:
        cj = os.path.join(ROOT, 'canvases', b, 'canvas.json')
        boards = json.load(open(cj, encoding='utf-8')).get('boards', {}) if os.path.exists(cj) else {}
        frames = {k.replace('.dc.html', ''): v for k, v in boards.items()}
        lines += ['## %s' % b.upper(), '', '| 원본 시안 | 원본 JPG | 크기 | A 완성본 | B 합성본 | B 사진 |', '|---|---|---|---|---|---|']
        for p in sorted(glob.glob(os.path.join(ROOT, 'preview', b, '*.html'))):
            name = os.path.basename(p)[:-5]
            if name == 'index':
                continue
            html = open(p, encoding='utf-8').read()
            photos = sorted(set(re.findall(r'assets/%s/[\w.-]+\.(?:jpg|jpeg|png|webp)' % b, html)))
            fr = frames.get(name, {})
            orig = '— (신규 홍보 배너)' if name.startswith('Promo_') else '`%s/%s.jpg`' % (ORIG[b], name)
            size = '%s×%s' % (fr.get('w', '?'), fr.get('h', '?'))
            lines.append('| `canvases/%s/%s.dc.html`<br>%s | %s | %s | `preview/%s/%s.html` | `exports/B/%s/%s.jpg` | %s |'
                         % (b, name, fr.get('title', ''), orig, size, b, name, b, name, '<br>'.join('`%s`' % x for x in photos) or '—'))
            total += 1
        lines.append('')
    lines.insert(5, '총 %d개 시안.' % total)
    lines.insert(6, '')
    open(os.path.join(ROOT, 'docs', 'MANIFEST.md'), 'w', encoding='utf-8').write('\n'.join(lines))
    print('docs/MANIFEST.md', total)


if __name__ == '__main__':
    main()
