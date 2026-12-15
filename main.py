"""Minimum spanning tree weight, exact integers, fastest-solver entry.

Reads the only file in /input (<id>.in: "n m" then m lines "u v w",
0 <= w < 2**62, loops and repeated edges allowed) and writes the MST
total weight, or -1 when the graph is disconnected, to /output/<id>.out.

Speed choices, all measured locally against a plain tuple Kruskal:
- integers are scanned in C, never per line: for a large input the
  space/LF separators are rewritten to commas and the stdlib JSON C
  scanner parses the whole integer list (the format is plain decimal
  integers separated by one space or LF, so this is exact, including
  weights past 2**53); small inputs use map/int over bytes.split and
  skip the json import;
- edges are never materialised as tuples: the three columns are sliced
  out of the flat integer list and only an index list is sorted, keyed
  by the weight column, so the sort compares plain ints;
- union-find find is inlined with path halving and union by size, and
  the scan stops the moment the tree has n-1 edges.
"""

import os


def solve(data):
    if len(data) > 900000:
        from json import loads

        a = loads(
            b"[" + data.replace(b"\n", b",").replace(b" ", b",").rstrip(b",") + b"]"
        )
    else:
        a = list(map(int, data.split()))
    n = a[0]
    if n == 1:
        return 0
    u_col = a[2::3]
    v_col = a[3::3]
    w_col = a[4::3]
    order = sorted(range(len(w_col)), key=w_col.__getitem__)
    parent = list(range(n))
    size = [1] * n
    total = 0
    need = n - 1
    for i in order:
        ru = u_col[i]
        while parent[ru] != ru:
            parent[ru] = parent[parent[ru]]
            ru = parent[ru]
        rv = v_col[i]
        while parent[rv] != rv:
            parent[rv] = parent[parent[rv]]
            rv = parent[rv]
        if ru != rv:
            if size[ru] < size[rv]:
                ru, rv = rv, ru
            parent[rv] = ru
            size[ru] += size[rv]
            total += w_col[i]
            need -= 1
            if not need:
                return total
    return -1


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    name = os.listdir(in_dir)[0]
    with open(os.path.join(in_dir, name), "rb") as f:
        data = f.read()
    answer = solve(data)
    out_name = name[:-2] + "out" if name.endswith(".in") else name + ".out"
    with open(os.path.join(out_dir, out_name), "w") as f:
        f.write(str(answer) + "\n")


if __name__ == "__main__":
    main()
