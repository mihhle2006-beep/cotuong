#!/usr/bin/env python3
"""Run Pikafish on every position in fens.json -> results.json.
Usage: python3 run_pikafish.py <path-to-pikafish> [depth=20]
Scores are from the side to move, in centipawns (mate N -> +-(30000-N))."""
import json, os, subprocess, sys

ENGINE = sys.argv[1]
DEPTH = int(sys.argv[2]) if len(sys.argv) > 2 else 20
fens = json.load(open("fens.json"))
p = subprocess.Popen([ENGINE], stdin=subprocess.PIPE, stdout=subprocess.PIPE, text=True, bufsize=1,
                     cwd=os.path.dirname(os.path.abspath(ENGINE)))  # pikafish.nnue sits next to the binary


def send(cmd):
    p.stdin.write(cmd + "\n")
    p.stdin.flush()


def until(prefix):
    lines = []
    while True:
        line = p.stdout.readline()
        if not line:
            sys.exit("engine stopped; last lines:\n" + "\n".join(lines[-5:]))
        lines.append(line.strip())
        if line.startswith(prefix):
            return lines


def search(fen, extra=""):
    send(f"position fen {fen} - - 0 1")
    send(f"go depth {DEPTH}{extra}")
    best = {}
    for line in until("bestmove"):
        t = line.split()
        if t[0] != "info" or "pv" not in t or "score" not in t or "bound" in line:
            continue
        i = t.index("score")
        v = int(t[i + 2])
        if t[i + 1] == "mate":
            v = (30000 - abs(v)) * (1 if v > 0 else -1)
        k = int(t[t.index("multipv") + 1]) if "multipv" in t else 1
        best[k] = {"move": t[t.index("pv") + 1], "score": v, "pv": t[t.index("pv") + 1:][:8]}
    return [best[k] for k in sorted(best)]


send("uci"); until("uciok")
send(f"setoption name Threads value {os.cpu_count() or 1}")
send("setoption name Hash value 256")
send("setoption name MultiPV value 3")
send("isready"); until("readyok")

out = {}
for key, (fen, played) in fens.items():
    top = search(fen)
    mine = search(fen, f" searchmoves {played}")[0]
    out[key] = {"played": played, "playedScore": mine["score"], "loss": top[0]["score"] - mine["score"], "best": top}
    print(key, "best", top[0]["move"], top[0]["score"], "| played", played, mine["score"], flush=True)
send("quit")
json.dump(out, open("results.json", "w"), separators=(",", ":"))
print("wrote results.json")
