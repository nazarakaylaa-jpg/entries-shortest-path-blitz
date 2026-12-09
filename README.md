# entries-shortest-path-blitz

[![make.fun · u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
[![rank](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/nazarakaylaa-jpg/entries-shortest-path-blitz/rank.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
[![reward](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/nazarakaylaa-jpg/entries-shortest-path-blitz/reward.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)

# Shortest Path Blitz — Fastest Exact Solver

A Python 3.13 (standard library only) solver for the make.fun
"Shortest Path Blitz: Fastest Solver Wins" bounty
(u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6).
Entered on [make.fun](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6).

## Task

For each query `(s, t)` of one case, write the least total weight of a
directed path from `s` to `t`, or `-1` when `t` is unreachable. Edge
weights are integers from 0 to 10^12, parallel edges and self-loops are
allowed, `s == t` answers 0, and answers are exact integers (some pass
2^53, so no floats anywhere).

## Run

The program is `main.py` at the repository root. It reads one case from
`/input/<id>.in` and writes its answers to `/output/<id>.out`
(standard input/output are not used).

```sh
python3 main.py
```

## How it is fast

- One Dijkstra run per distinct query source, stopping as soon as every
  target of that source is settled; queries are grouped by source, so
  repeated query pairs cost nothing extra.
- Edges and heap entries are packed into single integers
  (`(weight << 15) | head`, `(dist << 15) | node`), so the inner loop
  does no tuple unpacking.
- Distance / seen / target arrays are reused across sources with a
  generation stamp — no O(N) reset per source.
- Input is parsed in one C-level pass (`bytes.split` + `map(int, ...)`).
- A no-edges fast path answers `0` for `s == t`, `-1` otherwise.

## Local verification

All four public examples in the kit match their reference outputs
(`ex1-brief`, `ex2-edges`, `ex3-single`, `p1-practice`), the practice
test runs in ~0.12 s on this machine (cap 1.6 s), and the solver was
cross-checked against an independent Dijkstra on 60 random graphs
(parallel edges, self-loops, 0-weight cycles, weights up to 10^12)
plus hand-made edge cases (M = 0, `s == t` with a self-loop, answers
above 2^53).
