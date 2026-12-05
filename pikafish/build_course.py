#!/usr/bin/env python3
"""Build the page's `const DATA=[...]` from lines_gen.json (gen_lines.py) and the lesson text (course_text.py).
Usage: python3 build_course.py <page.html> [lines_gen.json]

Per line: moves with Vietnamese names, the engine score after every move (Red's side, `ev`), moves that
Pikafish rates as good as the learner's move (`alt`, within 20 centipawns), the fork ply (`f`) where it
leaves the lesson's main line, and a label from the final score (`v`), unless the text fixes one.
A line whose text has `cut` keeps only that many plies."""
import json, sys
import xq
from course_text import TEXT, ORDER

page = sys.argv[1]
gen = {x['id']: x for x in json.load(open(sys.argv[2] if len(sys.argv) > 2 else 'lines_gen.json', encoding='utf-8'))}
TOL = 20
html = open(page, encoding='utf-8').read()
_, idx = xq.load_data(html)

data = []
for lid in ORDER:
    L, T = gen[lid], TEXT[lid]
    side = L['side']
    plies = L['plies'][:T['cut']] if 'cut' in T else L['plies']
    mv = [p['mv'] for p in plies]
    ev = [p['score'] if i % 2 == 0 else -p['score'] for i, p in enumerate(plies)]
    alt = {}
    for i, p in enumerate(plies):
        if p['mine'] and p['loss'] <= TOL:
            best = p['top'][0]['score']
            others = [x for x in p['top'] if x['move'] != p['move'] and best - x['score'] <= TOL]
            if others:
                alt[str(i + 1)] = [xq.from_uci(x['move']) + [x['name']] for x in others]
    final_red = ev[-1] if 'cut' in T else L['final_red']  # a cut line ends where the lesson text says
    final = final_red if side == 'r' else -final_red
    v = T.get('v') or ('tot' if final >= 40 else 'can' if final > -50 else 'nhe' if final > -150 else 'manh')
    data.append({'id': lid, 'op': L['op'], 'side': side, 't': T['t'], 'v': v, 'n': T['n'], 'g': T['g'],
                 'mv': mv, 'notes': {str(k): t for k, t in T.get('notes', {}).items()}, 'ev': ev, 'alt': alt,
                 'final': final})

# Fork ply: first move that differs from the group's main line ('Bài học' line of the same op, else ply 1).
for x in data:
    if x['g'] == 'Bài học' and x['id'] in ('qc_k', 'uu_k'):
        x['f'] = 1
        continue
    main = next((y for y in data if y['op'] == x['op'] and y['id'] in ('qc_k', 'uu_k')), None)
    f = 1
    if main:
        while f <= min(len(main['mv']), len(x['mv'])) and main['mv'][f - 1][:4] == x['mv'][f - 1][:4]:
            f += 1
    x['f'] = f

for x in data:
    print(f"{x['id']:7} {x['v']:4} f={x['f']:2} plies={len(x['mv']):2} final(you)={x['final']:+5}  {x['t']}")
    del x['final']
lines = html.split('\n')
lines[idx] = 'const DATA=' + json.dumps(data, ensure_ascii=False, separators=(',', ':')) + ';'
open(page, 'w', encoding='utf-8').write('\n'.join(lines))
print('updated', page, len(data), 'lines')
