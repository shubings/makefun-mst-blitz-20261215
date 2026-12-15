"""Exact minimum spanning tree weight (Kruskal), tuned for speed.

Reads the only file in /input (<id>.in): first line "n m", then m lines
"u v w" (0-based vertices, 0 <= w < 2^62). Writes one line to
/output/<id>.out: the exact MST total weight, or -1 if disconnected.
MAKEFUN_INPUT_DIR / MAKEFUN_OUTPUT_DIR override the directories when set.

Speed choices: the whole file is parsed with one C-level split + map(int);
edges are built as (u, v, w) tuples by C-level slicing/zip and sorted by
weight with a C-level itemgetter key (no tie comparisons on endpoints); union-find (path halving + union by size) is inlined in
the scan loop with local-variable binding, and the scan stops as soon as
n-1 tree edges are taken. Python big ints keep huge weights and totals
exact. Standard library only.
"""
from operator import itemgetter
from os import environ, listdir, makedirs, path


def main():
    in_dir = environ.get("MAKEFUN_INPUT_DIR") or "/input"
    out_dir = environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    try:
        names = listdir(in_dir)
    except OSError:
        in_dir = "."
        names = [n for n in listdir(in_dir) if n.endswith(".in")]
    name = names[0]
    with open(path.join(in_dir, name), "rb") as f:
        data = f.read()

    nl = data.find(b"\n")
    head = data[:nl].split() if nl >= 0 else data.split()
    n = int(head[0])
    m = int(head[1]) if len(head) > 1 else 0

    if n <= 1:
        ans = 0
    elif m < n - 1:
        ans = -1
    else:
        nums = list(map(int, data[nl + 1:].split()))
        edges = list(zip(nums[0::3], nums[1::3], nums[2::3]))
        del nums, data
        edges.sort(key=itemgetter(2))

        parent = list(range(n))
        size = [1] * n
        need = n - 1
        taken = 0
        total = 0
        for u, v, w in edges:
            if u == v:
                continue
            ru = u
            while parent[ru] != ru:
                parent[ru] = parent[parent[ru]]
                ru = parent[ru]
            rv = v
            while parent[rv] != rv:
                parent[rv] = parent[parent[rv]]
                rv = parent[rv]
            if ru == rv:
                continue
            if size[ru] < size[rv]:
                ru, rv = rv, ru
            parent[rv] = ru
            size[ru] += size[rv]
            total += w
            taken += 1
            if taken == need:
                break
        ans = total if taken == need else -1

    out_name = name[:-3] + ".out" if name.endswith(".in") else name + ".out"
    try:
        makedirs(out_dir, exist_ok=True)
        out_path = path.join(out_dir, out_name)
    except OSError:
        out_path = out_name
    with open(out_path, "w", encoding="ascii") as f:
        f.write(str(ans) + "\n")


if __name__ == "__main__":
    main()
