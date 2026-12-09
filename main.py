"""Shortest Path Blitz — fastest exact Dijkstra per distinct source.

Reads the single case in /input/<id>.in, writes Q answers to /output/<id>.out.
Python 3.13, standard library only. Exact integers throughout (no floats).
"""

import os
from heapq import heappop, heappush

INF = float("inf")  # sentinel larger than any path; never used in arithmetic


def main():
    in_dir = "/input"
    out_dir = "/output"
    names = os.listdir(in_dir)
    in_name = names[0]
    case_id = in_name[:-3] if in_name.endswith(".in") else in_name
    in_path = os.path.join(in_dir, in_name)
    out_path = os.path.join(out_dir, case_id + ".out")

    with open(in_path, "rb") as f:
        data = f.read()
    nums = list(map(int, data.split()))
    n = nums[0]
    m = nums[1]
    q = nums[2]
    # Extra validation: the token count must match the declared sizes exactly.
    if len(nums) != 3 + 3 * m + 2 * q:
        raise SystemExit("input token count mismatch")

    answers = ["-1"] * q
    hp_pop = heappop
    hp_push = heappush

    if m == 0:
        # No edges: only s == t is reachable, with distance 0.
        idx = 3
        for i in range(q):
            s = nums[idx]
            t = nums[idx + 1]
            idx += 2
            if s == t:
                answers[i] = "0"
    else:
        adj = [[] for _ in range(n)]
        idx = 3
        for _ in range(m):
            u = nums[idx]
            v = nums[idx + 1]
            w = nums[idx + 2]
            idx += 3
            adj[u].append((v, w))

        # Group query indices by source.
        by_source = {}
        for i in range(q):
            s = nums[idx]
            t = nums[idx + 1]
            idx += 2
            group = by_source.get(s)
            if group is None:
                by_source[s] = [(i, t)]
            else:
                group.append((i, t))

        for s, queries in by_source.items():
            # Bytearray target flags: cheaper than a set lookup per pop.
            need = bytearray(n)
            remaining = 0
            for _, t in queries:
                if not need[t]:
                    need[t] = 1
                    remaining += 1
            if remaining == 1 and need[s]:
                # Every query from this source is s == t; answer 0, no search.
                for i, _ in queries:
                    answers[i] = "0"
                continue
            dist = [INF] * n
            dist[s] = 0
            heap = [(0, s)]
            while heap:
                d, u = hp_pop(heap)
                if d != dist[u]:
                    continue
                if need[u]:
                    remaining -= 1
                    if remaining == 0:
                        break
                au = adj[u]
                for v, w in au:
                    nd = d + w
                    if nd < dist[v]:
                        dist[v] = nd
                        hp_push(heap, (nd, v))
            for i, t in queries:
                dt = dist[t]
                answers[i] = "-1" if dt == INF else str(dt)

    out = "\n".join(answers) + "\n"
    if len(answers) != q:  # self-check before exiting
        raise SystemExit("answer count mismatch")
    out_b = out.encode()
    os.makedirs(out_dir, exist_ok=True)
    with open(out_path, "wb") as f:
        f.write(out_b)
    os.chmod(out_path, 0o644)
    # Extra validation: the written file must hold exactly what we produced.
    if os.path.getsize(out_path) != len(out_b):
        raise SystemExit("output size mismatch")


if __name__ == "__main__":
    main()
