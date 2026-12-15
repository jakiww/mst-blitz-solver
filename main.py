"""Minimum Spanning Tree Blitz solver.

Reads the one graph file in the input directory and writes the exact
total weight of its minimum spanning tree (or -1 when the graph is
not connected) to the matching file in the output directory.

Method: Kruskal. The whole input is split and converted with
map(int, ...) in C, then one iterator over the numbers feeds
zip(it, it, it), which hands out the edges three numbers at a time
with no sliced copies of the list. Each edge is packed into a
single integer (weight << 32 | u << 16 | v; vertices are below
50,000 < 2**16 and weights below 2**62, so the packing is exact
and sorting the packed integers sorts by weight). Loops are
dropped while packing, since a loop can never join two trees.
Union-find with union by size and path halving then scans the
sorted edges once, stopping as soon as the tree holds n - 1
edges. Repeated edges and zero weights need no special case. The
total is a Python integer, so answers past 2**63 stay exact.
"""

import os


def solve(data):
    nums = list(map(int, data.split()))
    n = nums[0]
    if n == 1:
        return 0
    it = iter(nums[2:])
    edges = [(w << 32) | (u << 16) | v
             for u, v, w in zip(it, it, it) if u != v]
    edges.sort()
    parent = list(range(n))
    size = [1] * n
    total = 0
    taken = 0
    need = n - 1
    for e in edges:
        u = (e >> 16) & 65535
        v = e & 65535
        ru = parent[u]
        if ru != u:
            while parent[ru] != ru:
                parent[ru] = parent[parent[ru]]
                ru = parent[ru]
            parent[u] = ru
        rv = parent[v]
        if rv != v:
            while parent[rv] != rv:
                parent[rv] = parent[parent[rv]]
                rv = parent[rv]
            parent[v] = rv
        if ru != rv:
            if size[ru] < size[rv]:
                ru, rv = rv, ru
            parent[rv] = ru
            size[ru] += size[rv]
            total += e >> 32
            taken += 1
            if taken == need:
                return total
    return -1


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR") or "/input"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    name = os.listdir(in_dir)[0]
    with open(os.path.join(in_dir, name), "rb") as f:
        data = f.read()
    answer = solve(data)
    out_name = name[:-3] + ".out" if name.endswith(".in") else name + ".out"
    with open(os.path.join(out_dir, out_name), "w") as f:
        f.write(str(answer) + "\n")


main()
