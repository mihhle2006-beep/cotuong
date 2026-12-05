#!/usr/bin/env python3
"""Put the review data (build_review.py output) into the page's `const GAMES=...;` line.
Usage: python3 inject_review.py <page.html> <review.json>"""
import sys
page, data = sys.argv[1], open(sys.argv[2], encoding='utf-8').read().strip()
lines = open(page, encoding='utf-8').read().split('\n')
hits = [i for i, ln in enumerate(lines) if ln.startswith('const GAMES=')]
assert len(hits) == 1, hits
lines[hits[0]] = f'const GAMES={data};'
open(page, 'w', encoding='utf-8').write('\n'.join(lines))
print('updated', page)
