#!/usr/bin/env bash
# Rebuild songs.json, cards and the PDF.
# Needs: python3, pandoc (>= 3.1) and typst (https://github.com/typst/typst).
set -euo pipefail
cd "$(dirname "$0")"
[[ "${1:-}" == "--resolve" ]] && python3 tools/resolve.py   # re-query iTunes previews
python3 tools/build_songs.py
python3 tools/make_cards.py
pandoc cards/cards.md -o cards/bingo-cards.pdf --pdf-engine=typst --pdf-engine-opt=--font-path=cards/fonts
cp cards/bingo-cards.pdf docs/bingo-cards.pdf
echo "Done: cards/bingo-cards.pdf"
