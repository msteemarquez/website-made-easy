#!/bin/bash
# Website Made Easy: pack the kit into a zip.
#   tools/pack-kit.sh                 the standard kit          -> dist/website-made-easy.zip
#   tools/pack-kit.sh <buyer-folder>  a buyer's own kit         -> buyers/<buyer-folder>/website-made-easy.zip
#       Anything in buyers/<buyer-folder>/clients/ is added to their kit's clients/ folder
#       (for example a client folder you prepared with brand files, references and intake answers).
set -euo pipefail
cd "$(dirname "$0")/.."
ROOT="$PWD"
client="${1:-}"
tmp="$(mktemp -d)"
trap 'rm -rf "$tmp"' EXIT

rsync -a --exclude ".DS_Store" kit/website-made-easy "$tmp/"
# The example site always ships with fresh copies of the library files, so it runs as-is.
cp kit/website-made-easy/library/tokens.css kit/website-made-easy/library/base.css \
   kit/website-made-easy/library/motion/motion.css kit/website-made-easy/library/motion/motion.js \
   "$tmp/website-made-easy/clients/example-morgan-hale/site/assets/"
# The bakery sample keeps its own brand files, but always gets the current motion library.
cp kit/website-made-easy/library/motion/motion.css kit/website-made-easy/library/motion/motion.js \
   "$tmp/website-made-easy/clients/sample-bayside-bakery/site/assets/"

if [ -n "$client" ]; then
  src="buyers/$client"
  [ -d "$src/clients" ] || { echo "No folder $src/clients. Put the client folders you prepared in there."; exit 1; }
  rsync -a --exclude ".DS_Store" "$src/clients/" "$tmp/website-made-easy/clients/"
  out="$ROOT/$src/website-made-easy.zip"
else
  mkdir -p dist
  out="$ROOT/dist/website-made-easy.zip"
fi

rm -f "$out"
(cd "$tmp" && zip -qr -X "$out" website-made-easy)
echo "Packed: $out ($(du -h "$out" | cut -f1))"
