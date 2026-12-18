# 32 Road Networks: Fastest Python Shortest Paths

[![make.fun · u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5](https://make.fun/badge/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5.svg)](https://make.fun/bounty/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5)
[![rank](https://make.fun/badge/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5/Qeiii87/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5/rank.svg)](https://make.fun/bounty/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5)
[![reward](https://make.fun/badge/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5/Qeiii87/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5/reward.svg)](https://make.fun/bounty/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5)

For each of up to 32 directed weighted maps (N ≤ 5000, M ≤ 25000, up to 10
hubs), report how many nodes are reachable from the nearest hub and the sum
of their shortest distances — as fast as possible in pure Python 3.13,
standard library only.

## Algorithm

One multi-source Dijkstra per map, tuned for CPU time:

- **One-pass parse** — the whole case file is tokenised in C with
  `list(map(int, data.split()))`; no line-by-line reading.
- **Packed edges** — each road is a single int `(v << 20) | w`
  (w ≤ 10^6 < 2^20) in a per-node adjacency list, built by walking the
  flat number list three at a time with `zip(it, it, it)`.
- **Packed heap entries** — `(dist << 13) | node` (N ≤ 5000 < 8192), so
  heap comparisons are plain integer compares with no tuple allocation.
  The C `_heapq` module is imported directly, so the pure-Python
  `heapq.py` is never compiled on the read-only grader filesystem.
- **Settle-time accounting** — reachable count and distance sum are
  accumulated as nodes pop off the heap with their final distance; stale
  entries are skipped by comparing against the recorded distance, and
  the search stops as soon as every node has settled. Zero-length roads,
  parallel roads, self-loops and unreachable parts all fall out of the
  standard relaxation rule.

## Run it

The grader places one case at `/input/<id>.in` and expects the answer at
`/output/<id>.out` (stdin is empty, stdout is not read):

```sh
python3 -P -s main.py
```

For local testing, when `/input` does not exist the program reads the same
format from stdin and writes to stdout:

```sh
printf '1\n5 6 2\n0 3\n0 1 4\n1 2 2\n3 2 1\n2 4 5\n0 4 10\n3 1 10\n' | python3 -P -s main.py
# 5 11
```

Input: line 1 is `T`; each map is `N M S`, a line of `S` hub indices, then
`M` lines `u v w` (directed, `0 ≤ w ≤ 10^6`). Output: one line per map,
`<reachable count> <sum of shortest distances>`.

---
Built for [make.fun](https://make.fun/bounty/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5?ref=qei-ii) · ref=qei-ii
