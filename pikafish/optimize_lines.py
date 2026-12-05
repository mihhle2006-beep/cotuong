#!/usr/bin/env python3
"""Fix weak learner moves in the lesson lines and store the engine score of every move.
Usage: python3 optimize_lines.py <page.html> <lines_audit.json> <path-to-pikafish> [threshold=60] [depth=20]

For each line, the first learner move that loses more than `threshold` centipawns against Pikafish's
choice is replaced by that choice, and the rest of the line is replayed with Pikafish's best moves for
both sides (same length as before). Each line then gets `ev`: the score after every move, from Red's
side, in centipawns. Lines labelled `loi` (mistakes to avoid) keep their mistake on purpose.
Prints what changed; notes for replaced moves must be rewritten by hand."""
import json, sys
import xq

page, audit_path, engine_path = sys.argv[1:4]
threshold = int(sys.argv[4]) if len(sys.argv) > 4 else 60
depth = int(sys.argv[5]) if len(sys.argv) > 5 else 20

html = open(page, encoding='utf-8').read()
data, idx = xq.load_data(html)
audit = json.load(open(audit_path, encoding='utf-8'))
eng = xq.Engine(engine_path, multipv=1)


def score_line(mv):
    """Engine score after each move, from Red's side."""
    b, ev = xq.board_start(), []
    for i, m in enumerate(mv):
        b = xq.apply(b, m)
        red_next = i % 2 == 1
        s = eng.search(xq.fen(b, red_next), depth)[0]['score']
        ev.append(s if red_next else -s)
    return ev


changes = []
for L in data:
    a = audit[L['id']]
    fix = None if L['v'] == 'loi' else next(
        (r for r in a['plies'] if r['mine'] and r['loss'] > threshold), None)
    if fix:
        k = fix['ply'] - 1
        b = xq.board_start()
        for m in L['mv'][:k]:
            b = xq.apply(b, m)
        new = L['mv'][:k]
        for i in range(k, len(L['mv'])):
            red = i % 2 == 0
            u = fix['best'][0]['move'] if i == k else eng.search(xq.fen(b, red), depth)[0]['move']
            m = xq.from_uci(u)
            new.append(m + [xq.vn_name(b, m)])
            b = xq.apply(b, m)
        old = [m[4] for m in L['mv'][k:]]
        L['mv'] = new
        changes.append({'id': L['id'], 'ply': k + 1, 'old': old, 'new': [m[4] for m in new[k:]],
                        'loss': fix['loss']})
        print(f"{L['id']}: ply {k + 1} {old[0]} (loss {fix['loss']}) -> {new[k][4]}", flush=True)
        print('   old:', ', '.join(old), '\n   new:', ', '.join(m[4] for m in new[k:]), flush=True)
    if fix:
        L['ev'] = score_line(L['mv'])
    else:  # Reuse the audit: score of the played move, from the mover's side.
        L['ev'] = [r['score'] if r['side'] == 'r' else -r['score'] for r in a['plies']]
eng.quit()

lines = html.split('\n')
lines[idx] = 'const DATA=' + json.dumps(data, ensure_ascii=False) + ';'
open(page, 'w', encoding='utf-8').write('\n'.join(lines))
json.dump(changes, open('optimize_changes.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('updated', page, '-', len(changes), 'line(s) changed')
