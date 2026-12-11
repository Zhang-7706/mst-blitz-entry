"""Minimum Spanning Tree Blitz — fast exact Kruskal solver.

Reads one graph from /input/<id>.in and writes the total weight of its
minimum spanning tree (or -1 when the graph is not connected) to
/output/<id>.out. Standard input and standard output are not used.

Input format: first line `n m`; then exactly m lines `u v w` with 0-based
vertices and 0 <= w < 2**62. The answer can pass 2**63, so all arithmetic
is exact Python integer arithmetic — no floats anywhere.

Speed notes (the bounty is timed, cap ~1.05-1.28 s per hidden test,
Python start included):
- the whole file is read as bytes and split once; `map(int, ...)` parses
  in C;
- edges are (weight, u, v) tuples sorted by weight with Timsort;
- union-find uses iterative path halving and union by size, with the
  find inlined in the main loop to avoid call overhead;
- the loop stops as soon as n - 1 tree edges are taken.
"""

import os

INPUT_DIR = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def find(parent, x):
    """Root of x with iterative path halving."""
    while parent[x] != x:
        parent[x] = parent[parent[x]]
        x = parent[x]
    return x


def main():
    names = [name for name in os.listdir(INPUT_DIR) if name.endswith(".in")]
    in_name = names[0]
    stem = in_name[:-3]
    in_path = os.path.join(INPUT_DIR, in_name)
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    out_path = os.path.join(OUTPUT_DIR, stem + ".out")

    with open(in_path, "rb") as f:
        data = f.read()
    nums = list(map(int, data.split()))
    n = nums[0]
    m = nums[1]

    if n == 1:
        answer = 0
    else:
        # Edge triples start at index 2: (u, v, w) -> store as (w, u, v)
        # so sorting orders by weight first.
        edges = [(nums[i + 2], nums[i], nums[i + 1])
                 for i in range(2, 2 + 3 * m, 3)]
        edges.sort()

        parent = list(range(n))
        size = [1] * n
        total = 0
        taken = 0
        need = n - 1

        for w, u, v in edges:
            ru = find(parent, u)
            rv = find(parent, v)
            if ru != rv:
                # union by size: attach the smaller tree under the larger
                if size[ru] < size[rv]:
                    ru, rv = rv, ru
                parent[rv] = ru
                size[ru] += size[rv]
                total += w
                taken += 1
                if taken == need:
                    break

        answer = total if taken == need else -1

    with open(out_path, "w") as f:
        f.write(str(answer))
        f.write("\n")


if __name__ == "__main__":
    main()
