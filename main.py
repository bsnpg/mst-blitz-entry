"""Minimum Spanning Tree Blitz — fast exact MST total weight.

Reads one undirected weighted graph and writes the total weight of its
minimum spanning tree, or -1 when the graph is disconnected.

Grader contract (from the kit spec): the program runs once per test case as
`python3 main.py` under Python 3.13, standard library only. It reads the
graph from /input/<id>.in (the only file in /input) and writes its answer
to /output/<id>.out. Standard input is closed and standard output is not
read, so the answer must go to the file, not to stdout.

Input format: first line `n m`; then exactly m lines `u v w` with
0 <= u, v < n and 0 <= w < 2**62. Loops (u == v) and repeated edges are
allowed; n is at least 1; a one-vertex graph is connected with answer 0.
The answer can pass 2**63, so it is written in full as a decimal integer.

Method: Kruskal's algorithm. Edges are sorted once by weight (a single
C-level sort of (weight, u, v) triples) and scanned with an iterative
union-find (path halving + union by size). The scan stops as soon as
n - 1 edges are taken, so dense graphs never pay for the tail of the
sorted list. Loops need no special case: both ends find the same root
and the edge is skipped by the union test.
"""

import os
import sys


def solve_from_bytes(data):
    """Return the MST total weight, or -1 if the graph is disconnected."""
    # Parse in one streaming pass: the token iterator yields n, m, then
    # (u, v, w) triples in file order. Building (u, v, w) triples straight
    # from the iterator and sorting them by weight with a key avoids the
    # intermediate full int list plus three sliced lists of the first
    # version, which measured about twice as slow on the practice case
    # and on repeated-weight inputs. Equal weights may tie in any order:
    # every minimum spanning tree has the same total weight.
    tokens = data.split()
    if len(tokens) < 2:
        # No usable input (never happens under the grader, which always
        # mounts one case file): fail soft instead of raising StopIteration.
        return -1
    it = map(int, tokens)
    n = next(it)
    next(it)  # m: the triple count follows from the input length
    edges = list(zip(it, it, it))
    edges.sort(key=lambda e: e[2])

    parent = list(range(n))
    size = [1] * n
    total = 0
    taken = 0
    need = n - 1

    for u, v, w in edges:
        # Find u's root with path halving (iterative: no recursion limit).
        while parent[u] != u:
            parent[u] = parent[parent[u]]
            u = parent[u]
        ru = u
        # Find v's root with path halving.
        while parent[v] != v:
            parent[v] = parent[parent[v]]
            v = parent[v]
        if ru != v:
            # Union by size: attach the smaller tree under the larger.
            if size[ru] < size[v]:
                tmp = ru
                ru = v
                v = tmp
            parent[v] = ru
            size[ru] += size[v]
            total += w
            taken += 1
            if taken == need:
                break

    return total if taken == need else -1


def main():
    in_file = None
    try:
        for name in os.listdir("/input"):
            if name.endswith(".in"):
                in_file = os.path.join("/input", name)
                break
    except OSError:
        pass

    if in_file is not None:
        with open(in_file, "rb") as f:
            data = f.read()
        answer = solve_from_bytes(data)
        base = os.path.basename(in_file)
        out_path = "/output/" + base[:-3] + ".out"
        os.makedirs("/output", exist_ok=True)
        with open(out_path, "w") as f:
            f.write(str(answer))
            f.write("\n")
    elif len(sys.argv) > 1:
        # Local convenience: python3 main.py <input-file> prints the answer.
        with open(sys.argv[1], "rb") as f:
            data = f.read()
        sys.stdout.write(str(solve_from_bytes(data)) + "\n")
    else:
        # Fallback: read the graph from stdin, print the answer.
        data = sys.stdin.buffer.read()
        sys.stdout.write(str(solve_from_bytes(data)) + "\n")


if __name__ == "__main__":
    main()
