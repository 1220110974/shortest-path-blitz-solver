#!/usr/bin/env python3
"""Fastest solver for the Shortest Path Blitz bounty.

One case file arrives in /input/<id>.in: a directed graph with
up to 25,000 nodes and 60,000 edges, plus up to 50,000 queries.
For each query (s, t) this program writes the least total weight
of a directed path from s to t, or -1 when t is unreachable, one
answer per line in /output/<id>.out. With no /input directory
(a local run) it reads the case from standard input and prints
the answers instead. Edge weights are non-negative and may be
zero, so Dijkstra's algorithm applies.

The trick is grouping the work by source. All queries that
start at the same node are answered by one Dijkstra run from
that node, and the run stops as soon as every target of that
source has been settled. Parallel edges are merged to the
lightest one before the search. The brief bounds the total reach
of a test — reachable nodes plus their outgoing edges, summed
over distinct sources — at 160,000, so this stays well inside
the 1.65-second caps.
"""

import heapq
import sys
from pathlib import Path

HUGE = 10 ** 30


def run_dijkstra(source, wanted, graph):
    """Least weights from source until every wanted node settles.

    Stopping early matters: a source with one nearby target
    should not pay for exploring the whole graph. A node taken
    off the heap with its recorded distance is final, which is
    why zero-weight edges cause no trouble.
    """
    best = {source: 0}
    heap = [(0, source)]
    settled = {}
    left = set(wanted)
    if source in left:
        settled[source] = 0
        left.discard(source)
    push = heapq.heappush
    pop = heapq.heappop
    while heap and left:
        d, node = pop(heap)
        if d != best.get(node):
            continue
        if node in left:
            settled[node] = d
            left.discard(node)
            if not left:
                break
        for nxt, w in graph[node]:
            nd = d + w
            if nd < best.get(nxt, HUGE):
                best[nxt] = nd
                push(heap, (nd, nxt))
    return settled


def make_graph(node_count, edges):
    """Adjacency lists keeping only the lightest parallel edge."""
    lightest = {}
    for u, v, w in edges:
        key = (u, v)
        if w < lightest.get(key, HUGE):
            lightest[key] = w
    graph = [[] for _ in range(node_count)]
    for (u, v), w in lightest.items():
        graph[u].append((v, w))
    return graph


def load_case():
    """Return (case bytes, output path or None) for this run."""
    import os

    in_dir = Path("/input")
    found = sorted(in_dir.glob("*.in")) if in_dir.is_dir() else []
    if not found:
        return sys.stdin.buffer.read(), None
    in_path = found[0]
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    return in_path.read_bytes(), out_dir / (in_path.stem + ".out")


def main():
    """Solve the case and write the answers out."""
    data, out_path = load_case()
    numbers = list(map(int, data.split()))
    if not numbers:
        if out_path is not None:
            out_path.write_text("", encoding="utf-8")
        return 0
    pos = 0
    n = numbers[pos]
    m = numbers[pos + 1]
    q = numbers[pos + 2]
    pos += 3
    edges = []
    for _ in range(m):
        edges.append((numbers[pos], numbers[pos + 1], numbers[pos + 2]))
        pos += 3
    queries = []
    for _ in range(q):
        queries.append((numbers[pos], numbers[pos + 1]))
        pos += 2
    graph = make_graph(n, edges)
    grouped = {}
    for qi, (s, t) in enumerate(queries):
        grouped.setdefault(s, []).append((qi, t))
    answers = [""] * q
    for source, wanted in grouped.items():
        targets = {t for _, t in wanted}
        found = run_dijkstra(source, targets, graph)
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
