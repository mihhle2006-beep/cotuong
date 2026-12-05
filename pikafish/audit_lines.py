#!/usr/bin/env python3
"""Check every move of every lesson line (const DATA in the page) with Pikafish.
Usage: python3 audit_lines.py <page.html> <path-to-pikafish> [depth=20] [out=lines_audit.json]
For each ply: best moves (MultiPV 3) and the score of the move the line plays, both from the side to move."""
import json, sys
import xq

page, engine_path = sys.argv[1], sys.argv[2]
depth = int(sys.argv[3]) if len(sys.argv) > 3 else 20
out_path = sys.argv[4] if len(sys.argv) > 4 else 'lines_audit.json'

data, _ = xq.load_data(open(page, encoding='utf-8').read())
eng = xq.Engine(engine_path)
cache = {}


def evaluate(f, u):
    if f not in cache:
        cache[f] = {'top': eng.search(f, depth), 'moves': {}}
    c = cache[f]
    if u not in c['moves']:
        hit = [x for x in c['top'] if x['move'] == u]
        c['moves'][u] = hit[0]['score'] if hit else eng.search(f, depth, f' searchmoves {u}')[0]['score']
    return c['top'], c['moves'][u]


out = {}
for L in data:
    b, rows = xq.board_start(), []
    for i, m in enumerate(L['mv']):
        red = i % 2 == 0
        f, u = xq.fen(b, red), xq.to_uci(m)
        top, sc = evaluate(f, u)
        rows.append({'ply': i + 1, 'side': 'r' if red else 'b', 'mine': (red == (L['side'] == 'r')),
                     'move': u, 'name': m[4], 'score': sc, 'loss': top[0]['score'] - sc,
                     'best': [{'move': x['move'], 'name': xq.vn_name(b, xq.from_uci(x['move'])), 'score': x['score'],
                               'pv': x['pv'][:10]} for x in top]})
        b = xq.apply(b, m)
    # Final position, from Red's point of view.
    red = len(L['mv']) % 2 == 0
    end = eng.search(xq.fen(b, red), depth)[0]
    out[L['id']] = {'title': L['t'], 'side': L['side'], 'label': L['v'], 'plies': rows,
                    'final_red': end['score'] if red else -end['score'], 'final_pv': end['pv'][:10]}
    worst = max((r for r in rows if r['mine']), key=lambda r: r['loss'])
    print(f"{L['id']:7} {L['v']:5} end(red) {out[L['id']]['final_red']:+5}  worst own move: ply {worst['ply']} "
          f"{worst['name']} loss {worst['loss']} (best {worst['best'][0]['name']})", flush=True)
eng.quit()
json.dump(out, open(out_path, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('wrote', out_path)
