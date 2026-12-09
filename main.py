"""Shortest Path Blitz — fastest exact solver.

Reads one case from /input/<id>.in, writes answers to /output/<id>.out.
One Dijkstra run per distinct query source, stopping as soon as every
target of that source is settled. Exact integers throughout (no floats):
path weights can pass 2**53.

Speed notes:
- input parsed in one C-level pass (bytes split + map(int, ...)).
- edges packed into a single int per edge: (weight << 15) | head, so the
  inner loop does no tuple unpacking (nodes < 2**15).
- heap entries are single packed ints too: (dist << 15) | node.
- distance/seen/target arrays are reused across sources with a
  generation stamp, so no O(N) reset per source.
- repeated query pairs cost nothing extra: queries are grouped by source
  and each distinct target is answered once from the settled distances.
"""

import os
import sys
from heapq import heappush, heappop

MASK = 32767  # nodes are numbered 0..N-1, N <= 25000 < 2**15


def solve(in_path, out_path):
    with open(in_path, "rb") as f:
        data = f.read().split()
    nums = list(map(int, data))
    n = nums[0]
    m = nums[1]
    q = nums[2]

    # Queries start at 3 + 3*m; edges occupy nums[3 : 3 + 3*m].
    qbase = 3 + 3 * m
    ans = [""] * q

    if m == 0:
        # No edges: only s == t is reachable, at distance 0.
        for i in range(q):
            s = nums[qbase + 2 * i]
            t = nums[qbase + 2 * i + 1]
            ans[i] = "0" if s == t else "-1"
        with open(out_path, "w") as f:
            f.write("\n".join(ans))
            f.write("\n")
        return

    adj = [[] for _ in range(n)]
    for i in range(m):
        u = nums[3 + 3 * i]
        v = nums[4 + 3 * i]
        w = nums[5 + 3 * i]
        adj[u].append((w << 15) | v)

    # Group queries by source: source -> list of (query index, target).
    by_src = {}
    for i in range(q):
        s = nums[qbase + 2 * i]
        t = nums[qbase + 2 * i + 1]
        lst = by_src.get(s)
        if lst is None:
            by_src[s] = [(i, t)]
        else:
            lst.append((i, t))

    dist = [0] * n
    seen = [0] * n
    need = [0] * n
    gen = 0

    for s, qlist in by_src.items():
        gen += 1
        # Mark this source's distinct targets (other than s itself).
        # s == t answers are 0 at once; the rest go in `pending`.
        rem = 0
        pending = []
        for i, t in qlist:
            if t == s:
                ans[i] = "0"
            else:
                pending.append((i, t))
                if need[t] != gen:
                    need[t] = gen
                    rem += 1

        dist[s] = 0
        seen[s] = gen
        heap = [s]
        while heap:
            x = heappop(heap)
            d = x >> 15
            u = x & MASK
            if d != dist[u]:
                continue
            if need[u] == gen:
                rem -= 1
                if rem == 0:
                    break
            for e in adj[u]:
                v = e & MASK
                nd = d + (e >> 15)
                if seen[v] != gen or nd < dist[v]:
                    dist[v] = nd
                    seen[v] = gen
                    heappush(heap, (nd << 15) | v)

        for i, t in pending:
            ans[i] = str(dist[t]) if seen[t] == gen else "-1"

    with open(out_path, "w") as f:
        f.write("\n".join(ans))
        f.write("\n")


def main(argv):
    if len(argv) >= 3:
        in_path, out_path = argv[1], argv[2]
    else:
        names = [nm for nm in os.listdir("/input") if nm.endswith(".in")]
        in_path = "/input/" + names[0]
        os.makedirs("/output", exist_ok=True)
        out_path = "/output/" + names[0][:-3] + ".out"
    solve(in_path, out_path)


if __name__ == "__main__":
    main(sys.argv)
