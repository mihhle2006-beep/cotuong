"""Shared helpers: lesson DATA <-> board, FEN, UCI and Vietnamese move names, and a small UCI engine wrapper."""
import json, os, re, subprocess

START = ["rheakaehr", ".........", ".c.....c.", "p.p.p.p.p", ".........",
         ".........", "P.P.P.P.P", ".C.....C.", ".........", "RHEAKAEHR"]
VN = {'R': 'Xe', 'H': 'Mã', 'E': 'Tượng', 'A': 'Sĩ', 'K': 'Tướng', 'C': 'Pháo', 'P': 'Tốt'}
TO_FEN = {'h': 'n', 'e': 'b', 'H': 'N', 'E': 'B'}
FROM_FEN = {v: k for k, v in TO_FEN.items()}
FILES = 'abcdefghi'


def is_red(p):
    return p.isupper()


def board_start():
    return [list(r) for r in START]


def apply(b, m):
    g = [r[:] for r in b]
    g[m[2]][m[3]] = g[m[0]][m[1]]
    g[m[0]][m[1]] = '.'
    return g


def fen(b, red_to_move):
    rows = []
    for r in b:
        s, n = '', 0
        for ch in r:
            if ch == '.':
                n += 1
            else:
                if n:
                    s += str(n)
                    n = 0
                s += TO_FEN.get(ch, ch)
        rows.append(s + (str(n) if n else ''))
    return '/'.join(rows) + (' w' if red_to_move else ' b')


def from_fen(f):
    rows = f.split()[0].split('/')
    b = []
    for r in rows:
        row = []
        for ch in r:
            if ch.isdigit():
                row += ['.'] * int(ch)
            else:
                row.append(FROM_FEN.get(ch, ch))
        b.append(row)
    return b, f.split()[1] == 'w'


def to_uci(m):
    return f"{FILES[m[1]]}{9 - m[0]}{FILES[m[3]]}{9 - m[2]}"


def from_uci(u):
    return [9 - int(u[1]), FILES.index(u[0]), 9 - int(u[3]), FILES.index(u[2])]


def vn_name(b, m):
    """Vietnamese notation, e.g. 'Pháo 2 bình 5', 'Mã 8 tiến 7', 'Pháo sau bình 6'."""
    r0, c0, r1, c1 = m[:4]
    p = b[r0][c0]
    red = is_red(p)
    t = p.upper()
    fnum = (lambda c: 9 - c) if red else (lambda c: c + 1)
    # Same piece on the same file -> trước/sau (front/rear) instead of the file number.
    same = [r for r in range(10) if b[r][c0] == p]
    if len(same) == 2:
        front = min(same) if red else max(same)
        who = 'trước' if r0 == front else 'sau'
    elif len(same) >= 3:
        order = sorted(same) if red else sorted(same, reverse=True)
        who = ['trước', 'giữa', 'sau'][min(order.index(r0), 2)] if len(same) == 3 else str(order.index(r0) + 1)
    else:
        who = str(fnum(c0))
    fwd = (r1 < r0) if red else (r1 > r0)
    if r1 == r0:
        act, n = 'bình', fnum(c1)
    elif t in 'HEA':
        act, n = ('tiến' if fwd else 'thoái'), fnum(c1)
    else:
        act, n = ('tiến' if fwd else 'thoái'), abs(r1 - r0)
    return f"{VN[t]} {who} {act} {n}"


def load_data(html_text):
    """Return (lines, data_line_index, prefix, suffix) for the `const DATA=[...]` line of the page."""
    lines = html_text.split('\n')
    for i, ln in enumerate(lines):
        s = ln.strip()
        if s.startswith('const DATA='):
            body = s[len('const DATA='):]
            body = body[:-1] if body.endswith(';') else body
            return json.loads(body), i
    raise SystemExit('const DATA= not found')


class Engine:
    def __init__(self, path, threads=None, hash_mb=256, multipv=3):
        self.p = subprocess.Popen([path], stdin=subprocess.PIPE, stdout=subprocess.PIPE, text=True, bufsize=1,
                                  cwd=os.path.dirname(os.path.abspath(path)))
        self.send('uci'); self.until('uciok')
        self.send(f'setoption name Threads value {threads or os.cpu_count() or 1}')
        self.send(f'setoption name Hash value {hash_mb}')
        self.send(f'setoption name MultiPV value {multipv}')
        self.send('isready'); self.until('readyok')

    def send(self, cmd):
        self.p.stdin.write(cmd + '\n')
        self.p.stdin.flush()

    def until(self, prefix):
        out = []
        while True:
            line = self.p.stdout.readline()
            if not line:
                raise SystemExit('engine stopped: ' + '\n'.join(out[-5:]))
            out.append(line.strip())
            if line.startswith(prefix):
                return out

    def search(self, f, depth, extra=''):
        """Same parsing as run_pikafish.py: scores from side to move, mate N -> +-(30000-N)."""
        self.send(f'position fen {f} - - 0 1')
        self.send(f'go depth {depth}{extra}')
        best = {}
        for line in self.until('bestmove'):
            t = line.split()
            if t[0] != 'info' or 'pv' not in t or 'score' not in t or 'bound' in line:
                continue
            i = t.index('score')
            v = int(t[i + 2])
            if t[i + 1] == 'mate':
                v = (30000 - abs(v)) * (1 if v > 0 else -1)
            k = int(t[t.index('multipv') + 1]) if 'multipv' in t else 1
            best[k] = {'move': t[t.index('pv') + 1], 'score': v, 'pv': t[t.index('pv') + 1:]}
        return [best[k] for k in sorted(best)]

    def newgame(self):
        self.send('ucinewgame'); self.send('isready'); self.until('readyok')

    def quit(self):
        self.send('quit')
