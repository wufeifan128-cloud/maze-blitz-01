# 64-Maze Blitz — fastest Python maze solver

[![make.fun · u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)
[![rank](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/wufeifan128-cloud/maze-blitz-01/rank.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)
[![reward](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/wufeifan128-cloud/maze-blitz-01/reward.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)

For each maze in a batch, the fewest 4-directional steps from `S` to `E`,
or `-1` if `E` is unreachable. Python 3.13, standard library only.

## Run it

In grading the program reads the single file in `/input` and writes the
answers to `/output/<same stem>.out`:

```sh
python3 main.py
```

It also accepts explicit paths (`python3 main.py in.txt out.txt`) and,
with neither, reads stdin and writes stdout.

## How it is fast

Bidirectional breadth-first search on a flat grid padded with a wall
border (no per-neighbour bounds checks), one signed distance array
(positive from `S`, negative from `E`), level-by-level frontiers with the
smaller side always expanded first, and unrolled neighbour checks. A
wall-free maze is answered directly with the Manhattan distance. On the
public practice test (40 mazes, ~212k cells) it runs in ~0.017 s of CPU
time locally, about 2.4× faster than the plain BFS reference described
in the kit, and ~100× faster on mazes where one end is boxed into a
small pocket (the other side's search ends as soon as its frontier is
exhausted).

Revision (2026-12-09): before building the padded grid, adjacent `S`/`E`
answers `1` at once and an end with no open neighbour answers `-1` at
once, so boxed-in ends skip the BFS entirely; all 3 public examples
still match their references byte-for-byte.
