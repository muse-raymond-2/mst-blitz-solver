#!/usr/bin/env python3
"""Minimum spanning tree weight (Kruskal) or -1 when disconnected.

Reads one graph: first line "V E", then E lines "u v w" (0-based
endpoints, integer weights, possibly negative; self-loops and duplicate
edges allowed). Prints one integer: the exact total weight of the MST,
or -1 when the graph is not connected.

Harness fallback: when /input holds exactly one *.in file, the graph is
read from that file instead of stdin and the answer is also written to
/output/<same id>.out. Nothing is ever written into the repository dir.
"""

import os
import sys


def read_input():
    """Return (tokens, case_id) where case_id is None for stdin input."""
    try:
        names = [n for n in os.listdir("/input")
                 if n.endswith(".in") and os.path.isfile(os.path.join("/input", n))]
    except OSError:
        names = []
    if len(names) == 1:
        path = os.path.join("/input", names[0])
        with open(path, "rb") as f:
            return f.read().split(), names[0][:-3]
    return sys.stdin.buffer.read().split(), None


def mst_weight(tokens):
    if not tokens:
        return -1
    it = iter(tokens)
    v = int(next(it))
    e = int(next(it))
    if v <= 1:
        return 0
    if e < v - 1:
        return -1
    edges = []
    append = edges.append
    for _ in range(e):
        try:
            u = int(next(it))
            wv = int(next(it))
            w = int(next(it))
        except StopIteration:
            break
        if u != wv:  # self-loops can never join the tree
            append((w, u, wv))
    edges.sort()  # tuples sort by weight first, so Kruskal takes edges cheapest-first
    parent = list(range(v))
    size = [1] * v
    taken = 0
    total = 0
    for w, u, wv in edges:
        # find with path halving
        ru = u
        while parent[ru] != ru:
            parent[ru] = parent[parent[ru]]
            ru = parent[ru]
        rv = wv
        while parent[rv] != rv:
            parent[rv] = parent[parent[rv]]
            rv = parent[rv]
        if ru != rv:
            if size[ru] < size[rv]:
                ru, rv = rv, ru
            parent[rv] = ru
            size[ru] += size[rv]
            total += w
            taken += 1
            if taken == v - 1:
                break
    return total if taken == v - 1 else -1


def main():
    tokens, case_id = read_input()
    ans = mst_weight(tokens)
    out = str(ans) + "\n"
    sys.stdout.write(out)
    if case_id is not None:
        out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
        path = os.path.join(out_dir, case_id + ".out")
        with open(path, "w") as f:
            f.write(out)
        os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
