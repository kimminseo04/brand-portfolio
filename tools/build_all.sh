#!/bin/sh
# Rebuild every artboard in order: brand generators, then the promo layer (banners, cards + mains, detail/landing sections).
set -e
cd "$(dirname "$0")/.."
python3 generators/nocturne/cinematic.py
python3 generators/muon/build.py
python3 generators/ranok/rbuild.py
python3 generators/promo/build.py
python3 generators/promo/cards.py
python3 generators/promo/pages.py
python3 tools/preview.py
python3 tools/site_boards.py
echo "done. If a detail/landing page height changed, update its h in canvases/<brand>/canvas.json (node tools/screenshot.js . shots prints page sizes)."
