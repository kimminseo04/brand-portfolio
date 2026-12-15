# Brand portfolio — notes for Claude

Portfolio of three **fictional** brand groups (NOCTURNE & CO. liquor, MUON home living, RANOK seaside stay).
Read `docs/PROJECT_BRIEF.md` first: confirmed copy, colours, fonts, what was rejected, and what is left to do.

## Working rules from the owner
- Reply in Korean. Every English copy line gets a Korean translation next to it.
- No Christmas versions.
- Never invent product facts (price, size, check-in time…): use `[YOUR PRICE]`, `[00]cm`-style placeholders.
- Liquor pages keep the fictional-brand note and the alcohol warning.
- Copy is the owner's call: offer several candidates with translations and let them pick; don't silently rewrite confirmed copy.
- Don't use third-party photos (e.g. from the youonejae.com reference) in the work itself; references are for mood only.

## PR comments (Claude ↔ GPT relay)
- Every PR comment Claude posts must start with `[Claude]` as its very first characters, including short acknowledgements.
  The GPT relay (`tools/relay/gpt-relay.ps1`) treats an untagged comment as the owner's, so an untagged Claude reply makes GPT answer it and the two can loop.
- Comments starting with `[GPT]` are GPT's; untagged comments are the owner's. See `docs/AUTOMATION.md`.

## Layout
- `canvases/<brand>/` — artboard sources (`*.dc.html`) and `canvas.json` (frame positions/sizes) from the Claude design canvases.
  They are Design Component pages: `<x-dc>` markup, `<helmet>` for fonts, `{{holes}}` filled by `renderVals()`, `<sc-for>`/`<sc-if>`.
  Only the RANOK `Landing.dc.html` has real state (time of day, room, nights, guests, booked).
- `generators/muon/build.py`, `generators/ranok/rbuild.py` — Python that writes the MUON and RANOK artboards
  (scenes are drawn as inline SVG by `objects.py` / `rscenes.py`). Edit the generator, then run it, rather than hand-editing
  those generated files. NOCTURNE files were written by hand: edit them directly.
- `tools/preview.py` — builds `preview/` (plain HTML you can open in a browser; RANOK landing shown in its default state, buttons inert).
- `references/` — the reference images the owner sent.

## Commands
```
python3 generators/muon/build.py      # rewrites canvases/muon/*.dc.html (not canvas.json)
python3 generators/ranok/rbuild.py    # rewrites canvases/ranok/*.dc.html (not canvas.json)
python3 tools/preview.py              # writes preview/ ; open preview/index.html
```

## Live canvases (claude.ai, owner-only)
- NOCTURNE & CO.: https://claude.ai/artifact/MmGwpSvHqeV4dyzrTnPR3f
- MUON: https://claude.ai/artifact/AYdggXBtdiXCeygoLKBmRD
- RANOK: https://claude.ai/artifact/WN9SVsnnYJicQ9g35DP2zz
The files here were copied from those canvases on 2026-12-08. If the owner edits a canvas by hand afterwards, this copy is behind.
