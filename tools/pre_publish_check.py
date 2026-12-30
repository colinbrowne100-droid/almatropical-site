#!/usr/bin/env python3
"""Checks the pages in site/ BEFORE they are published: every page listed in tools/site_facts.json must still
contain its required wording (company name, number, registered office, contact) and none of the forbidden wording
or placeholder text. Run: python3 tools/pre_publish_check.py   (exit 1 = do not publish)."""
import json, os, sys
root = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
F = json.load(open(os.path.join(root, 'tools', 'site_facts.json')))
fails = []
for page, rules in F['pages'].items():
    f = os.path.join(root, 'site', 'index.html' if page == '/' else page.strip('/'))
    if not os.path.exists(f): fails.append(f'{page}: file missing'); continue
    body = open(f, encoding='utf-8').read()
    for m in rules.get('must', []):
        if m not in body: fails.append(f'{page}: required wording missing: "{m}"')
    for m in rules.get('must_not', []):
        if m in body: fails.append(f'{page}: wording that must not appear: "{m}"')
    for m in F.get('placeholders', []):
        if m.lower() in body.lower(): fails.append(f'{page}: placeholder text left in: "{m}"')
print('Pre-publish check:', 'FAIL' if fails else 'OK')
for x in fails: print(' ', x)
sys.exit(1 if fails else 0)
