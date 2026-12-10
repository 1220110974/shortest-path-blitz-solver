#!/usr/bin/env python3
"""Shortest Path Blitz: fastest solver.

The grader drops one case file into /input/<id>.in; this program
writes, for each query (s, t), the least total weight of a
directed path from s to t, or -1 when t cannot be reached, one
answer per line in /output/<id>.out. When /input is absent (a
local run) it reads the case from standard input and prints the
answers instead.

The work is grouped by source: all queries sharing one source
are answered by a single Dijkstra run from that source, and the
run stops as soon as every target of that source is settled.
The brief bounds the total reach of a test (reachable nodes and
their outgoing edges, summed over distinct sources) at 160,000,
so this stays well inside the time caps. Parallel edges are
merged to the lightest one before the search starts.
"""

import heapq
import sys
from pathlib import Path

INF = 10 ** 30


def dijkstra(start, targets, graph):
    """Least weights from start until every target is settled.

    Zero-weight edges are fine here: Dijkstra only needs
    non-negative weights, and a settled node is final.
    """
    dist = {start: 0}
    heap = [(0, start)]
    found = {}
    remaining = set(targets)
    remaining.discard(start)
    if start in targets:
        found[start] = 0
    push = heapq.heappush
    pop = heapq.heappop
    while heap and remaining:
        d, node = pop(heap)
        if d != dist.get(node):
            continue
        if node in remaining:
            found[node] = d
            remaining.discard(node)
            if not remaining:
                break
        for nxt, w in graph[node]:
            nd = d + w
            if nd < dist.get(nxt, INF):
                dist[nxt] = nd
                push(heap, (nd, nxt))
    return found


def build_graph(count, edges):
    """Adjacency lists with only the lightest edge per (u, v)."""
    lightest = {}
    for u, v, w in edges:
        key = (u, v)
        if w < lightest.get(key, INF):
            lightest[key] = w
    graph = [[] for _ in range(count)]
    for (u, v), w in lightest.items():
        graph[u].append((v, w))
    return graph


def read_case():
    """Return (text, output path or None) for this run."""
    in_dir = Path("/input")
    in_files = sorted(in_dir.glob("*.in")) if in_dir.is_dir() else []
    if not in_files:
        return sys.stdin.buffer.read(), None
    import os

    in_path = in_files[0]
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    return in_path.read_bytes(), out_dir / (in_path.stem + ".out")


def main():
    """Solve the case and write the answers out."""
    data, out_path = read_case()
    numbers = list(map(int, data.split()))
    if not numbers:
        if out_path is not None:
            out_path.write_text("", encoding="utf-8")
        return 0
    index = 0
    n = numbers[index]
    m = numbers[index + 1]
    q = numbers[index + 2]
    index += 3
    edges = []
    for _ in range(m):
        edges.append((numbers[index], numbers[index + 1], numbers[index + 2]))
        index += 3
    queries = []
    for _ in range(q):
        queries.append((numbers[index], numbers[index + 1]))
        index += 2
    graph = build_graph(n, edges)
    by_source = {}
    for qi, (s, t) in enumerate(queries):
        by_source.setdefault(s, []).append((qi, t))
    answers = [""] * q
    for source, wanted in by_source.items():
        targets = {t for _, t in wanted}
        found = dijkstra(source, targets, graph)
        for qi, t in wanted:
            answers[qi] = str(found.get(t, -1))
    text = "\n".join(answers) + ("\n" if answers else "")
    if out_path is not None:
        out_path.write_text(text, encoding="utf-8")
    else:
        sys.stdout.write(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
