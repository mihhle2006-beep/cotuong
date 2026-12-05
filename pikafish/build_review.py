#!/usr/bin/env python3
"""Turn fens.json + results.json into the GAMES data used by the "Xem lại ván của bạn" lesson.
Usage: python3 build_review.py [fens.json] [results.json] > review.json"""
import json, re, sys
import xq

fens = json.load(open(sys.argv[1] if len(sys.argv) > 1 else 'fens.json'))
res = json.load(open(sys.argv[2] if len(sys.argv) > 2 else 'results.json'))


def names(b, red, pv, n=6):
    out = []
    for u in pv[:n]:
        m = xq.from_uci(u)
        if b[m[0]][m[1]] == '.' or xq.is_red(b[m[0]][m[1]]) != red:
            break
        out.append(xq.vn_name(b, m))
        b, red = xq.apply(b, m), not red
    return out


games = {}
for key, (f, played) in fens.items():
    g = re.match(r'[A-Z]+', key).group(0)
    b, red = xq.from_fen(f)
    r = res[key]
    pm = xq.from_uci(played)
    games.setdefault(g, {'side': 'r' if red else 'b', 'pos': []})['pos'].append({
        'k': key,
        'p': [''.join(row) for row in b],
        'mv': pm + [xq.vn_name(b, pm)],
        's': r['playedScore'],
        'loss': r['loss'],
        'best': [{'mv': xq.from_uci(x['move']) + [xq.vn_name(b, xq.from_uci(x['move']))], 's': x['score'],
                  'pv': names(b, red, x['pv'])} for x in r['best']],
    })
json.dump(games, sys.stdout, ensure_ascii=False, separators=(',', ':'))
