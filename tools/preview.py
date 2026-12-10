"""Turn the canvas sources (.dc.html) into plain HTML files you can open in a browser.

    python3 tools/preview.py            -> preview/<brand>/<Artboard>.html + preview/index.html

The .dc.html files only run inside the Claude design canvas. This script makes
static copies for looking at them locally: it moves the <helmet> fonts/styles into
<head>, fills {{holes}} from a defaults file when one exists, expands <sc-for> /
<sc-if>, and drops click handlers. Interactions (RANOK landing buttons) only work
on the canvas itself.
"""
import html
import json
import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, 'canvases')
OUT = os.path.join(ROOT, 'preview')
DEFAULTS = {('ranok', 'Landing.dc.html'): os.path.join(ROOT, 'tools', 'ranok_landing_defaults.json')}


def lookup(ctx, path):
    cur = ctx
    for part in path.split('.'):
        if isinstance(cur, dict) and part in cur:
            cur = cur[part]
        else:
            return None
    return cur


def fill(text, ctx):
    def rep(m):
        expr = m.group(1).strip()
        if expr in ('true', 'false'):
            return expr
        v = lookup(ctx, expr)
        return '' if v is None else html.escape(str(v), quote=False)
    return re.sub(r'\{\{\s*([^}]+?)\s*\}\}', rep, text)


def expand(text, ctx):
    # sc-for (non-nested in these files)
    def do_for(m):
        lst = lookup(ctx, m.group(1).strip()) or []
        name = m.group(2)
        body = m.group(3)
        return ''.join(expand(body, dict(ctx, **{name: item})) for item in lst)
    text = re.sub(r'<sc-for\s+list="\{\{\s*([^}]+?)\s*\}\}"\s+as="(\w+)"[^>]*>([\s\S]*?)</sc-for>', do_for, text)

    def do_if(m):
        expr = m.group(1).strip()
        v = {'true': True, 'false': False}.get(expr, lookup(ctx, expr))
        return expand(m.group(2), ctx) if v else ''
    text = re.sub(r'<sc-if\s+value="\{\{\s*([^}]+?)\s*\}\}"[^>]*>([\s\S]*?)</sc-if>', do_if, text)
    return fill(text, ctx)


def convert(brand, name, src):
    helmet = re.search(r'<helmet>([\s\S]*?)</helmet>', src)
    head_extra = helmet.group(1) if helmet else ''
    body = re.search(r'<x-dc>([\s\S]*?)</x-dc>', src).group(1)
    body = re.sub(r'<helmet>[\s\S]*?</helmet>', '', body)
    ctx = {}
    dfile = DEFAULTS.get((brand, name))
    if dfile and os.path.exists(dfile):
        ctx = json.load(open(dfile, encoding='utf-8'))
    body = expand(body, ctx)
    body = re.sub(r'\s+onClick="[^"]*"', '', body)
    title = re.search(r'<title>(.*?)</title>', src)
    lang = re.search(r'<html lang="(\w+)"', src)
    # Landing pages are responsive; every other board has a fixed width, so phones scale it to fit instead of cutting it off.
    pv = re.search(r'"\$preview":\{"width":(\d+)', src)
    vp = 'width=device-width, initial-scale=1' if name.startswith('Landing') or not pv else 'width=%s' % pv.group(1)
    return ('<!doctype html>\n<html lang="%s">\n<head>\n<meta charset="utf-8">\n<meta name="viewport" content="%s">\n'
            '<title>%s</title>\n%s\n</head>\n<body>\n%s\n</body>\n</html>\n'
            % (lang.group(1) if lang else 'ko', vp, title.group(1) if title else name, head_extra.strip(), body.strip()))


def main():
    index = []
    for brand in sorted(os.listdir(SRC)):
        bdir = os.path.join(SRC, brand)
        if not os.path.isdir(bdir):
            continue
        canvas = json.load(open(os.path.join(bdir, 'canvas.json'), encoding='utf-8'))
        os.makedirs(os.path.join(OUT, brand), exist_ok=True)
        items = []
        for name in canvas.get('order', []):
            src = open(os.path.join(bdir, name), encoding='utf-8').read()
            out_name = name.replace('.dc.html', '.html')
            with open(os.path.join(OUT, brand, out_name), 'w', encoding='utf-8') as f:
                f.write(convert(brand, name, src))
            b = canvas['boards'].get(name, {})
            items.append((out_name, b.get('title', name), b.get('w'), b.get('h')))
        index.append((brand, canvas.get('title', brand), items))
    rows = ''
    for brand, title, items in index:
        rows += '<h2>%s</h2><ul>' % html.escape(title)
        for f, t, w, h in items:
            rows += '<li><a href="%s/%s">%s</a> <small>%s×%s</small></li>' % (brand, f, html.escape(t), w, h)
        rows += '</ul>'
    with open(os.path.join(OUT, 'index.html'), 'w', encoding='utf-8') as f:
        f.write('<!doctype html><html lang="ko"><head><meta charset="utf-8"><title>Brand portfolio preview</title>'
                '<style>body{font-family:sans-serif;max-width:720px;margin:48px auto;padding:0 24px;line-height:1.7}small{color:#888}</style>'
                '</head><body><h1>Brand portfolio — preview</h1>%s</body></html>' % rows)
    print('wrote', OUT)


if __name__ == '__main__':
    main()
