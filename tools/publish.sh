#!/bin/sh
# Publish from a computer instead of from github.com: check, then push site/ to the live branch.
set -e
cd "$(dirname "$0")/.."
python3 tools/pre_publish_check.py
git subtree push --prefix site origin gh-pages
echo "Published. The live site updates in about a minute: https://almatropical.ie/"
