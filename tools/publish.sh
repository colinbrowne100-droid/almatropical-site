#!/bin/sh
# Publish from a computer instead of from github.com: check, then push site/ to the live branch.
set -e
cd "$(dirname "$0")/.."
python3 tools/pre_publish_check.py
# gh-pages is a generated copy of site/, so it is overwritten each time
git push --force origin "$(git subtree split --prefix site)":gh-pages
echo "Published. The live site updates in about a minute: https://almatropical.ie/"
