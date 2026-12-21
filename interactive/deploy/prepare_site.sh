#!/usr/bin/env bash
# Build the Netlify publish folder for the walkthrough.
# Usage: interactive/deploy/prepare_site.sh <empty output dir>
set -euo pipefail
here="$(cd "$(dirname "$0")" && pwd)"
out="${1:?give an output directory}"
mkdir -p "$out"
cp "$here/../index.html" "$out/index.html"
cp "$here/../dyes.webp" "$out/dyes.webp"
cp "$here/../atmo_breakdown.webp" "$out/atmo_breakdown.webp"
cp "$here/../og.png" "$out/og.png"
cp "$here/../../reports/arxiv/venus_clouds_preprint.pdf" "$out/venus_clouds_preprint.pdf"
cp "$here/netlify.toml" "$here/robots.txt" "$here/sitemap.xml" "$here/404.html" "$out/"
# Fail if a dash we do not use slipped in.
if grep -q $'\u2014\|\u2013' "$out"/*.html; then echo "em or en dash found" >&2; exit 1; fi
echo "Site ready in $out"
