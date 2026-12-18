"""Fastest multi-source Dijkstra over up to 32 directed road networks.

Reads the single case file in /input/<id>.in and writes one line per map
(reachable count, sum of shortest distances from the nearest hub) to
/output/<id>.out.  If /input is absent (local testing), reads stdin and
writes stdout instead.

Speed choices, all standard library only:
- one C-speed tokenisation pass: list(map(int, data.split()));
- edges packed into single ints ((v << 20) | w, since w <= 10^6 < 2^20)
  in per-node adjacency lists, built with a zip(it, it, it) triple walk;
- heap entries packed into single ints ((dist << 13) | node, since
  N <= 5000 < 8192), pushed/popped by the C _heapq module directly so
  the pure-Python heapq.py is never compiled;
- reachable count and distance sum accumulated as nodes settle, with an
  early stop once every node is settled (stale heap entries are skipped
  by comparing against the recorded distance).
"""

from os import listdir

try:
    from _heapq import heapify, heappop, heappush
except ImportError:  # pragma: no cover - _heapq ships with CPython
    from heapq import heapify, heappop, heappush

_INF = 1 << 62


def solve(data):
    """Return the answer text for one case file's bytes."""
    nums = list(map(int, data.split()))
    if not nums:
        return ""
    pos = 1
    out = []
    append = out.append
    push = heappush
    pop = heappop
    inf = _INF
    for _ in range(nums[0]):
        n = nums[pos]
        m = nums[pos + 1]
        s = nums[pos + 2]
        pos += 3
        hubs = nums[pos:pos + s]
        pos += s
        adj = [[] for _ in range(n)]
        end = pos + 3 * m
        it = iter(nums[pos:end])
        for u, v, w in zip(it, it, it):
            adj[u].append((v << 20) | w)
        pos = end
        dist = [inf] * n
        heap = []
        for h in hubs:
            dist[h] = 0
            heap.append(h)  # packed entry: (0 << 13) | hub
        heapify(heap)
        count = 0
        total = 0
        while heap:
            entry = pop(heap)
            u = entry & 8191
            d = entry >> 13
            if d != dist[u]:
                continue  # stale entry, a shorter path already settled u
            count += 1
            total += d
            if count == n:
                break
            for edge in adj[u]:
                v = edge >> 20
                nd = d + (edge & 1048575)
                if nd < dist[v]:
                    dist[v] = nd
                    push(heap, (nd << 13) | v)
        append(f"{count} {total}")
    return "\n".join(out) + "\n"


def main():
    try:
        names = listdir("/input")
    except OSError:
        names = []
    if names:
        name = names[0]
        for candidate in names:
            if candidate.endswith(".in"):
                name = candidate
                break
        with open("/input/" + name, "rb") as handle:
            data = handle.read()
        stem = name[:-3] if name.endswith(".in") else name
        with open("/output/" + stem + ".out", "w", encoding="utf-8") as handle:
            handle.write(solve(data))
    else:
        # Local fallback only: the grader always provides /input/<id>.in.
        from sys import stdin, stdout

        stdout.write(solve(stdin.buffer.read()))


if __name__ == "__main__":
    main()
