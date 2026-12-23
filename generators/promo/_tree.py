import re
BLOCK = ('div', 'section', 'header', 'footer', 'main', 'nav', 'article', 'aside')
TAG = re.compile(r'<(/?)(%s)\b[^>]*?(/?)>' % '|'.join(BLOCK))


def root_children(src):
    """Return (root_open_end, root_close_start, [(start, end), ...]) for the first block element after </helmet>."""
    i = src.index('</helmet>')
    m = TAG.search(src, i)
    assert m and not m.group(1)
    if 'zoom:' in src[m.start():m.end()]:  # 1920 desktop wrapper (photo.desktop1920): use the page root inside it
        m = TAG.search(src, m.end())
        assert m and not m.group(1)
    depth, start = 0, m.start()
    kids, kid_start = [], None
    for t in TAG.finditer(src, m.start()):
        if t.group(3):
            continue
        if not t.group(1):
            depth += 1
            if depth == 2:
                kid_start = t.start()
        else:
            depth -= 1
            if depth == 1 and kid_start is not None:
                kids.append((kid_start, t.end())); kid_start = None
            if depth == 0:
                return m.end(), t.start(), kids
    raise ValueError('unbalanced')
