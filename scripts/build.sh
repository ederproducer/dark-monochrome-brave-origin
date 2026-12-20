#!/usr/bin/env bash
# Valida o tema e empacota a distribuição em dist/dark-monochrome-brave-origin.zip.
# Para carregar no Brave Origin não é preciso descompactar nada: a pasta do
# projeto já é uma extensão de tema pronta para "Carregar sem compactação".
set -euo pipefail

ROOT="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")/.." && pwd)"
DIST="$ROOT/dist"
OUT="$DIST/dark-monochrome-brave-origin.zip"

cd "$ROOT"
python3 scripts/validate.py

mkdir -p "$DIST"
rm -f "$OUT"

zip -q -X -9 "$OUT" \
  manifest.json \
  icons/icon16.png \
  icons/icon48.png \
  icons/icon128.png \
  images/toolbar_background.png \
  images/ntp_background.png \
  README.md \
  LICENSE \
  CHANGELOG.md \
  CONTRIBUTING.md \
  preview.html \
  docs/INSTALL.md \
  docs/preview.png \
  scripts/build.sh \
  scripts/generate_assets.py \
  scripts/validate.py

echo "ZIP gerado: $OUT"
