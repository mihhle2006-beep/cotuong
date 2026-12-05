#!/usr/bin/env python3
"""Extend generated lines that stop in the middle of a fight.
Usage: python3 extend_lines.py <path-to-pikafish> [depth=24] [file=lines_gen.json]
A line is extended with Pikafish's best moves (both sides, at most 4 plies) while its last move is a capture
or a check, or the next best move is a capture. Fully scripted lines (uy_D, qc_x's trap) are extended too,
except uy_D which must keep its ending."""
import json, sys
import xq

engine_path = sys.argv[1]
DEPTH = int(sys.argv[2]) if len(sys.argv) > 2 else 24
FILE = sys.argv[3] if len(sys.argv) > 3 else 'lines_gen.json'
KEEP = {'uy_D'}

gen = json.load(open(FILE, encoding='utf-8'))
eng = xq.Engine(engine_path, multipv=3, hash_mb=512)
for L in gen:
    if L['id'] in KEEP:
        continue
    b, red = xq.board_start(), True
    for p in L['plies']:
        b, red = xq.apply(b, xq.from_uci(p['move'])), not red
    added = 0
    while added < 4:
        last = L['plies'][-1]
        top = eng.search(xq.fen(b, red), DEPTH)
        if not top:
            break
        u = top[0]['move']
        m = xq.from_uci(u)
        if not (last['capture'] or last.get('check') or b[m[2]][m[3]] != '.'):
            break
        mine = red == (L['side'] == 'r')
        L['plies'].append({'move': u, 'mv': m + [xq.vn_name(b, m)], 'mine': mine, 'score': top[0]['score'], 'loss': 0,
                           'capture': b[m[2]][m[3]] if b[m[2]][m[3]] != '.' else '',
                           'top': [{'move': x['move'], 'name': xq.vn_name(b, xq.from_uci(x['move'])),
                                    'score': x['score']} for x in top]})
        b, red = xq.apply(b, m), not red
        if xq.in_check(b, red):
            L['plies'][-1]['check'] = True
        added += 1
    if added:
        fin = eng.search(xq.fen(b, red), DEPTH)
        L['final_red'] = (fin[0]['score'] if red else -fin[0]['score']) if fin else L['final_red']
        print(f"{L['id']}: +{added} plies -> {', '.join(p['mv'][4] for p in L['plies'][-added:])}  end(red) {L['final_red']:+d}",
              flush=True)
eng.quit()
json.dump(gen, open(FILE, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('wrote', FILE)
