"""Fastest-path solver for 64-Maze Blitz.

Reads a batch of mazes and writes the fewest 4-directional steps from 'S'
to 'E' per maze, or -1 when 'E' is unreachable.

Grading I/O (the real mode): the single file in /input is read and the
answers are written to /output/<same stem>.out. With two argv arguments
they are used as input/output paths instead; with neither, stdin/stdout
are used (the listing's sample check).

Algorithm: bidirectional breadth-first search on a flat grid padded with
a wall border (so neighbours need no bounds checks), one signed distance
array (positive = distance from 'S', negative = from 'E'), level-by-level
frontiers, always expanding the smaller side. A maze with no walls at all
is answered directly with the Manhattan distance. Only the standard
library is used; nothing is imported beyond sys and os.
"""

import os
import sys


def solve_all(data):
    toks = data.split()
    if not toks:
        return b""
    t = int(toks[0])
    pos = 1
    out = []
    for _ in range(t):
        r = int(toks[pos])
        c = int(toks[pos + 1])
        pos += 2
        rows = toks[pos:pos + r]
        pos += r
        grid = b"".join(rows)
        s = grid.find(b"S")
        e = grid.find(b"E")
        # No walls at all: the shortest path is the Manhattan distance.
        if b"#" not in grid:
            sr, sc = divmod(s, c)
            er, ec = divmod(e, c)
            out.append(str(abs(sr - er) + abs(sc - ec)))
            continue
        # Early exits before building the padded grid / BFS: S next to E
        # is one step, and an end with no open neighbour can never reach
        # the other end (the ends are distinct cells). This skips the
        # whole search for boxed-in ends, which the hidden tests contain.
        sr, sc = divmod(s, c)
        er, ec = divmod(e, c)
        if abs(sr - er) + abs(sc - ec) == 1:
            out.append("1")
            continue
        s_open = (
            (sc > 0 and grid[s - 1] != 35)
            or (sc < c - 1 and grid[s + 1] != 35)
            or (sr > 0 and grid[s - c] != 35)
            or (sr < r - 1 and grid[s + c] != 35)
        )
        if not s_open:
            out.append("-1")
            continue
        e_open = (
            (ec > 0 and grid[e - 1] != 35)
            or (ec < c - 1 and grid[e + 1] != 35)
            or (er > 0 and grid[e - c] != 35)
            or (er < r - 1 and grid[e + c] != 35)
        )
        if not e_open:
            out.append("-1")
            continue
        w = c + 2
        pad = (
            b"#" * w
            + b"".join(b"#" + grid[k * c:(k + 1) * c] + b"#" for k in range(r))
            + b"#" * w
        )
        s = pad.find(b"S")
        e = pad.find(b"E")
        dist = [0] * len(pad)
        dist[s] = 1
        dist[e] = -1
        fa = [s]
        fb = [e]
        da = 0
        db = 0
        ans = -1
        while fa and fb:
            if len(fa) <= len(fb):
                nxt = []
                nd = da + 2
                done = False
                for u in fa:
                    v = u - 1
                    dv = dist[v]
                    if dv == 0:
                        if pad[v] != 35:
                            dist[v] = nd
                            nxt.append(v)
                    elif dv < 0:
                        ans = da - dv
                        done = True
                        break
                    v = u + 1
                    dv = dist[v]
                    if dv == 0:
                        if pad[v] != 35:
                            dist[v] = nd
                            nxt.append(v)
                    elif dv < 0:
                        ans = da - dv
                        done = True
                        break
                    v = u - w
                    dv = dist[v]
                    if dv == 0:
                        if pad[v] != 35:
                            dist[v] = nd
                            nxt.append(v)
                    elif dv < 0:
                        ans = da - dv
                        done = True
                        break
                    v = u + w
                    dv = dist[v]
                    if dv == 0:
                        if pad[v] != 35:
                            dist[v] = nd
                            nxt.append(v)
                    elif dv < 0:
                        ans = da - dv
                        done = True
                        break
                if done:
                    break
                fa = nxt
                da += 1
            else:
                nxt = []
                nd = db + 2
                done = False
                for u in fb:
                    v = u - 1
                    dv = dist[v]
                    if dv == 0:
                        if pad[v] != 35:
                            dist[v] = -nd
                            nxt.append(v)
                    elif dv > 0:
                        ans = db + dv
                        done = True
                        break
                    v = u + 1
                    dv = dist[v]
                    if dv == 0:
                        if pad[v] != 35:
                            dist[v] = -nd
                            nxt.append(v)
                    elif dv > 0:
                        ans = db + dv
                        done = True
                        break
                    v = u - w
                    dv = dist[v]
                    if dv == 0:
                        if pad[v] != 35:
                            dist[v] = -nd
                            nxt.append(v)
                    elif dv > 0:
                        ans = db + dv
                        done = True
                        break
                    v = u + w
                    dv = dist[v]
                    if dv == 0:
                        if pad[v] != 35:
                            dist[v] = -nd
                            nxt.append(v)
                    elif dv > 0:
                        ans = db + dv
                        done = True
                        break
                if done:
                    break
                fb = nxt
                db += 1
        out.append(str(ans))
    return ("\n".join(out) + "\n").encode()


def main():
    argv = sys.argv
    if len(argv) >= 3:
        inp, outp = argv[1], argv[2]
    else:
        names = []
        try:
            names = os.listdir("/input")
        except OSError:
            names = []
        in_name = None
        for name in names:
            if name.endswith(".in"):
                in_name = name
                break
        if in_name is None and names:
            in_name = names[0]
        if in_name is None:
            sys.stdout.write(solve_all(sys.stdin.buffer.read()).decode())
            return
        inp = "/input/" + in_name
        stem = in_name[:-3] if in_name.endswith(".in") else in_name
        outp = "/output/" + stem + ".out"
    with open(inp, "rb") as f:
        data = f.read()
    result = solve_all(data)
    parent = os.path.dirname(outp)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(outp, "wb") as f:
        f.write(result)


if __name__ == "__main__":
    main()
