# Brand portfolio — notes for Claude

Portfolio of three **fictional** brand groups (NOCTURNE & CO. liquor, MUON home living, RANOK seaside stay).
**Read `docs/STATUS.md` first** (sessions, branch locks, priorities, open items, how to report to the managing session). Then `docs/PROJECT_BRIEF.md`: confirmed copy, colours, fonts, what was rejected, and what is left to do.

## Working rules from the owner
- Reply in Korean. Every English copy line gets a Korean translation next to it.
- No Christmas versions.
- Product facts (price, ABV, size, stay info) come from `docs/FACTS.md` / `generators/common/facts.py` (owner decision 2026-12-10); anything not listed there stays a `[00]`-style placeholder.
- Liquor pages keep the fictional-brand note and the alcohol warning.
- Copy is the owner's call: offer several candidates with translations and let them pick; don't silently rewrite confirmed copy.
- Don't use third-party photos (e.g. from the youonejae.com reference) in the work itself; references are for mood only.

## Layout
- `canvases/<brand>/` — artboard sources (`*.dc.html`) and `canvas.json` (frame positions/sizes) from the Claude design canvases.
  They are Design Component pages: `<x-dc>` markup, `<helmet>` for fonts, `{{holes}}` filled by `renderVals()`, `<sc-for>`/`<sc-if>`.
  Only the RANOK `Landing.dc.html` has real state (time of day, room, nights, guests, booked).
- `generators/muon/build.py`, `generators/ranok/rbuild.py`, `generators/nocturne/build.py` — Python that writes the artboards
  (scenes are drawn as inline SVG by `objects.py` / `rscenes.py`). Edit the generator, then run it, rather than hand-editing
  those generated files. NOCTURNE: `generators/nocturne/cinematic.py` (this branch's look; `build.py` holds shared data/bottles and the Liner Notes draft).
- `tools/preview.py` — builds `preview/` (plain HTML you can open in a browser; RANOK landing shown in its default state, buttons inert).
- `references/` — the reference images the owner sent.

## Commands
```
python3 generators/muon/build.py      # rewrites canvases/muon/*.dc.html (not canvas.json)
python3 generators/ranok/rbuild.py    # rewrites canvases/ranok/*.dc.html (not canvas.json)
python3 tools/preview.py              # writes preview/ ; open preview/index.html
python3 generators/web/build.py       # writes web/ : responsive sites + card news per topic (주류·홈리빙·숙소)
node tools/export_web_cards.js        # card news JPGs per topic and ratio into exports/cards_web/
```

- `web/` — responsive HTML: `index.html` hub; `<brand>/index.html` homepage + product page (stacvore / slow-supper / villa);
  `cards/<brand>.html` card news that reflows to 4:5 · 1:1 · 9:16 · 16:9. Edit `generators/web/*.py`, not web/.

## Live canvases (claude.ai, owner-only)
- NOCTURNE & CO.: https://claude.ai/artifact/MmGwpSvHqeV4dyzrTnPR3f
- MUON: https://claude.ai/artifact/AYdggXBtdiXCeygoLKBmRD
- RANOK: https://claude.ai/artifact/WN9SVsnnYJicQ9g35DP2zz
The files here were copied from those canvases on 2026-12-08. If the owner edits a canvas by hand afterwards, this copy is behind.
