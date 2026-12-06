#!/usr/bin/env python3
"""Generate the opening lines of the course with Pikafish.
Usage: python3 gen_lines.py <path-to-pikafish> [depth=24] [out=lines_gen.json] [only=id1,id2]
With `only`, just those lines are generated and merged into an existing output file.

Each line starts with fixed moves (the opponent's choice we want to teach), then:
- learner moves: the first move of the opening system (PREF) that Pikafish rates within TOL centipawns
  of its best move (MultiPV 3); otherwise Pikafish's best move;
- opponent moves: Pikafish's best move.
The line stops at its target length, extended (at most 4 plies) while the next best move is a capture.
Every ply keeps the engine's top 3 moves and the score of the move played (side to move's view)."""
import json, sys
import xq

engine_path = sys.argv[1]
DEPTH = int(sys.argv[2]) if len(sys.argv) > 2 else 24
OUT = sys.argv[3] if len(sys.argv) > 3 else 'lines_gen.json'
TOL = 20

PREF = {
    'kh': ['h7e7', 'b7e7', 'h9g7', 'b9c7', 'i9h9', 'a9b9', 'g6g5', 'c6c5', 'i9i8', 'a9a8', 'g9e7', 'c9e7',
           'f9e8', 'd9e8'],
    # Pháo đầu (you are Red): right horse, right rook, pawn 7, left horse, then the rook goes out
    'pd': ['h0g2', 'i0h0', 'c3c4', 'b0c2', 'h0h6', 'g3g4', 'a0b0', 'b2c2', 'g0e2', 'c0e2', 'f0e1', 'd0e1'],
    # Bình phong mã (you are Black): both horses, rook to file 8, pawns 7/3, elephant, advisor
    'bp': ['h9g7', 'i9h9', 'b9c7', 'g6g5', 'c6c5', 'c9e7', 'g9e7', 'a9b9', 'a9a8', 'f9e8', 'd9e8'],
}
# A line can use its own preferences instead of its lesson's (Tốt để pháo inside lesson 5)
PREF_LINE = {
    'kh_tn': ['c9e7', 'h9g7', 'i9h9', 'g6g5', 'f9e8', 'd9e8', 'a9a8', 'b9a7'],
}
BP = ['h2e2', 'h9g7', 'h0g2', 'i9h9', 'i0h0', 'b9c7']  # Pháo 2 bình 5 Mã 8 tiến 7, Mã 2 tiến 3 Xe 9 bình 8, Xe 1 bình 2 Mã 2 tiến 3
SPEC = [
    # op, side, id, prefix, target plies
    ('kh', 'b', 'kh_pt', ['g0e2'], 18),
    ('kh', 'b', 'kh_tn', ['c3c4', 'b7c7'], 18),
    ('kh', 'b', 'kh_km', ['h0g2'], 18),
    ('kh', 'b', 'kh_sg', ['h2f2'], 18),
    ('kh', 'b', 'kh_qc', ['h2d2'], 18),
    ('pd', 'r', 'pd_k', ['h2e2', 'h9g7'], 20),
    ('pd', 'r', 'pd_x', ['h2e2', 'h9g7', 'e2e6', 'g7e6'], 8),
    ('pd', 'r', 'pd_m23', ['h2e2', 'b9c7'], 18),
    ('pd', 'r', 'pd_tp', ['h2e2', 'h7e7'], 18),
    ('pd', 'r', 'pd_np', ['h2e2', 'b7e7'], 18),
    ('pd', 'r', 'pd_t7', ['h2e2', 'g6g5'], 18),
    ('pd', 'r', 'pd_pt', ['h2e2', 'c9e7'], 18),
    ('bp', 'b', 'bp_k', BP + ['c3c4', 'g6g5', 'h0h6'], 20),
    ('bp', 'b', 'bp_th', BP + ['c3c4', 'g6g5', 'h0h4'], 20),
    ('bp', 'b', 'bp_57', BP + ['b2c2'], 20),
    ('bp', 'b', 'bp_56', BP + ['b2d2'], 20),
    ('bp', 'b', 'bp_t3', ['h2e2', 'h9g7', 'g3g4'], 18),
    ('bp', 'b', 'bp_hx', ['h2e2', 'h9g7', 'h0g2', 'i9h9', 'i0i1'], 18),
]
ONLY = set(sys.argv[4].split(',')) if len(sys.argv) > 4 else None
if ONLY:
    SPEC = [s for s in SPEC if s[2] in ONLY]

eng = xq.Engine(engine_path, multipv=3, hash_mb=512)
cache = {}


def top3(f):
    if f not in cache:
        cache[f] = eng.search(f, DEPTH)
    return cache[f]


def score_of(f, u):
    t = [x for x in top3(f) if x['move'] == u]
    return t[0]['score'] if t else eng.search(f, DEPTH, f' searchmoves {u}')[0]['score']


def is_capture(b, u):
    m = xq.from_uci(u)
    return b[m[2]][m[3]] != '.'


import os
keep = json.load(open(OUT, encoding='utf-8')) if ONLY and os.path.exists(OUT) else []
out = [x for x in keep if x['id'] not in (ONLY or ())]
for op, side, lid, prefix, target in SPEC:
    b, red, plies = xq.board_start(), True, []
    i = 0
    while True:
        f = xq.fen(b, red)
        top = top3(f)
        if not top:  # mate or stalemate
            break
        mine = red == (side == 'r')
        if i < len(prefix):
            u = prefix[i]
        elif mine:
            ok = [x['move'] for x in top if top[0]['score'] - x['score'] <= TOL]
            pref = [p for p in PREF_LINE.get(lid, PREF[op]) if p in ok]
            u = pref[0] if pref else top[0]['move']
        else:
            u = top[0]['move']
        m = xq.from_uci(u)
        assert xq.is_legal(b, red, m), (lid, i, u)
        sc = score_of(f, u)
        plies.append({'move': u, 'mv': m + [xq.vn_name(b, m)], 'mine': mine, 'score': sc,
                      'loss': top[0]['score'] - sc,
                      'capture': b[m[2]][m[3]] if b[m[2]][m[3]] != '.' else '',
                      'top': [{'move': x['move'], 'name': xq.vn_name(b, xq.from_uci(x['move'])), 'score': x['score']}
                              for x in top]})
        b, red, i = xq.apply(b, m), not red, i + 1
        if xq.in_check(b, red):
            plies[-1]['check'] = True
        if i >= target:
            nxt = top3(xq.fen(b, red))
            fixed = len(prefix) >= target  # a fully scripted line stops where the script ends
            if fixed or i >= target + 4 or not nxt or not is_capture(b, nxt[0]['move']):
                break
    fin = top3(xq.fen(b, red))
    final_red = (fin[0]['score'] if red else -fin[0]['score']) if fin else None
    out.append({'id': lid, 'op': op, 'side': side, 'plies': plies, 'final_red': final_red})
    worst = max((p for p in plies[len(prefix):] if p['mine']), key=lambda p: p['loss'], default=None)
    print(f"{lid:7} {len(plies):2} plies  end(red) {final_red:+5}  "
          + ' '.join(p['mv'][4] for p in plies[len(prefix) - 1:len(prefix) + 3])
          + (f"  | worst own: {worst['mv'][4]} loss {worst['loss']}" if worst else ''), flush=True)
    json.dump(out, open(OUT, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
eng.quit()
print('wrote', OUT)
