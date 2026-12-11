"""Shortest Path Blitz -- fastest single-source shortest path solver.

Reads one case from /input/<id>.in and writes the answers to
/output/<id>.out.  For every query (s, t) the answer is the least total
weight of a directed path from s to t, or -1 when t is unreachable.

Method: Dijkstra with a binary heap and exact integers, run once per
distinct query source, stopping as soon as every target asked from that
source is settled. When few sources ask few targets on a large graph,
each pair is instead solved with bidirectional Dijkstra on the reversed
graph, which explores far less. When every edge weight is tiny
(max weight <= 2) and the distance range is bounded, Dial's bucket
Dijkstra replaces the heap (no heap pushes/pops, just list appends).
Queries are grouped by source and de-duplicated by (s, t); s == t
answers 0 without any search.
"""

import os
from heapq import heappush, heappop

INF = 1 << 62  # larger than any possible path (< ~1e16)


def bidir(s, t, adj, radj, n):
    """Shortest path s -> t, or -1. Bidirectional Dijkstra, exact ints.

    Standard formulation: mu is updated when an edge relaxation reaches a
    vertex already reached from the other side; the search stops once the
    two heap tops sum to at least mu. Only used when a source asks few
    targets on a large graph, where it explores far less than a full
    Dijkstra from the source.
    """
    if s == t:
        return 0
    df = [INF] * n
    db = [INF] * n
    df[s] = 0
    db[t] = 0
    hf = [(0, s)]
    hb = [(0, t)]
    mu = INF
    while hf and hb:
        if hf[0][0] + hb[0][0] >= mu:
            break
        if hf[0][0] <= hb[0][0]:
            d, u = heappop(hf)
            if d != df[u]:
                continue
            for v, w in adj[u]:
                nd = d + w
                if nd < df[v]:
                    df[v] = nd
                    heappush(hf, (nd, v))
                    if db[v] != INF and nd + db[v] < mu:
                        mu = nd + db[v]
        else:
            d, u = heappop(hb)
            if d != db[u]:
                continue
            for v, w in radj[u]:
                nd = d + w
                if nd < db[v]:
                    db[v] = nd
                    heappush(hb, (nd, v))
                    if df[v] != INF and nd + df[v] < mu:
                        mu = nd + df[v]
    return -1 if mu == INF else mu


def _dial(s, tmap, adj, n, answers):
    """Dial's bucket Dijkstra for tiny integer weights (max edge weight <= 2).

    Buckets indexed by exact distance; scanned in increasing order, so the
    first time a node is popped from its bucket its distance is final.
    No heap: every relaxation is a list append, every pop a list pop.
    Only called when max_w * n is bounded (see the gate in main), so the
    bucket scan stays short; otherwise the heap path is used.
    """
    dist = [INF] * n
    is_t = bytearray(n)
    for t in tmap:
        is_t[t] = 1
    remaining = len(tmap)
    dist[s] = 0
    buckets = [[s]]
    cur = 0
    nb = 1
    while cur < nb:
        bk = buckets[cur]
        while bk:
            u = bk.pop()
            if dist[u] != cur:
                continue
            if is_t[u]:
                remaining -= 1
                if remaining == 0:
                    for t, idxs in tmap.items():
                        a = str(dist[t]) if dist[t] != INF else "-1"
                        for i in idxs:
                            answers[i] = a
                    return
            for v, w in adj[u]:
                nd = cur + w
                if nd < dist[v]:
                    dist[v] = nd
                    while nb <= nd:
                        buckets.append([])
                        nb += 1
                    buckets[nd].append(v)
        cur += 1
    for t, idxs in tmap.items():
        a = str(dist[t]) if dist[t] != INF else "-1"
        for i in idxs:
            answers[i] = a


def main():
    in_dir = "/input"
    out_dir = "/output"

    case = None
    for fn in os.listdir(in_dir):
        if fn.endswith(".in"):
            case = fn
            break
    cid = case[:-3]

    with open(os.path.join(in_dir, case), "rb") as f:
        nums = list(map(int, f.read().split()))

    n = nums[0]
    m = nums[1]
    q = nums[2]

    # Group queries by source, then by target (de-duplicates repeats).
    answers = [None] * q
    by_src = {}
    pos = 3 + 3 * m
    for i in range(q):
        s = nums[pos]
        t = nums[pos + 1]
        pos += 2
        if s == t:
            answers[i] = "0"
            continue
        d = by_src.get(s)
        if d is None:
            by_src[s] = {t: [i]}
        else:
            lst = d.get(t)
            if lst is None:
                d[t] = [i]
            else:
                lst.append(i)

    if m == 0:
        for i in range(q):
            if answers[i] is None:
                answers[i] = "-1"
    else:
        # Bidirectional search only pays when few sources ask few targets
        # on a large graph (e.g. the repeated-pairs shape). With many
        # sources (tiny components) or many targets per source, plain
        # per-source Dijkstra is better, so the reverse graph is only
        # built when the gate below can actually use it.
        use_bidir = len(by_src) <= 20 and n >= 1000 and any(
            len(tmap) <= 8 for tmap in by_src.values()
        )
        adj = [[] for _ in range(n)]
        radj = [[] for _ in range(n)] if use_bidir else None
        max_w = 0
        p = 3
        if radj is not None:
            for _ in range(m):
                u = nums[p]
                v = nums[p + 1]
                w = nums[p + 2]
                p += 3
                adj[u].append((v, w))
                radj[v].append((u, w))
                if w > max_w:
                    max_w = w
        else:
            for _ in range(m):
                adj[nums[p]].append((nums[p + 1], nums[p + 2]))
                if nums[p + 2] > max_w:
                    max_w = nums[p + 2]
                p += 3

        push = heappush
        pop = heappop

        for s, tmap in by_src.items():
            if use_bidir and len(tmap) <= 8:
                for t, idxs in tmap.items():
                    a = bidir(s, t, adj, radj, n)
                    for i in idxs:
                        answers[i] = str(a)
                continue
            if max_w <= 2 and max_w * n <= 200000:
                _dial(s, tmap, adj, n, answers)
                continue
            dist = [INF] * n
            targets = set(tmap)
            remaining = len(targets)
            dist[s] = 0
            heap = [(0, s)]
            while heap:
                d, u = pop(heap)
                if d != dist[u]:
                    continue
                if u in targets:
                    remaining -= 1
                    if remaining == 0:
                        break
                for v, w in adj[u]:
                    nd = d + w
                    if nd < dist[v]:
                        dist[v] = nd
                        push(heap, (nd, v))
            for t, idxs in tmap.items():
                a = str(dist[t]) if dist[t] != INF else "-1"
                for i in idxs:
                    answers[i] = a

    with open(os.path.join(out_dir, cid + ".out"), "w") as f:
        f.write("\n".join(answers))
        f.write("\n")


if __name__ == "__main__":
    main()
