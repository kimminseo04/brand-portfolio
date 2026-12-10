"""Write site/boards.js (the exhibit site's board list) from each brand's canvas.json order."""
import json, os

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')


def main():
    out = {}
    for b in ['ranok', 'nocturne', 'muon']:
        cj = json.load(open(os.path.join(ROOT, 'canvases', b, 'canvas.json'), encoding='utf-8'))
        out[b] = [[k.replace('.dc.html', '.html'), cj['boards'][k]['title'], cj['boards'][k]['w'], cj['boards'][k]['h']]
                  for k in cj['order'] if k in cj['boards']]
    with open(os.path.join(ROOT, 'site', 'boards.js'), 'w', encoding='utf-8') as fh:
        fh.write('const boards = ' + json.dumps(out, ensure_ascii=False, indent=2) + ';')
    print('site/boards.js', sum(len(v) for v in out.values()))


if __name__ == '__main__':
    main()
