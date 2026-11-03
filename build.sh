#!/bin/sh
# Build dist/two-button-decks.ankiaddon with the add-on files at the archive root.
set -e
cd "$(dirname "$0")"
mkdir -p dist
rm -f dist/two-button-decks.ankiaddon
zip -X dist/two-button-decks.ankiaddon __init__.py manifest.json config.json config.md LICENSE
