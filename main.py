import os


def solve_edges(us, vs, ws, n, m):
    order = sorted(range(m), key=ws.__getitem__)
    parent = [-1] * n  # root entries hold negative component size
    total = 0
    taken = 0
    need = n - 1
    for i in order:
        u = us[i]
        v = vs[i]
        if u == v:
            continue
        ru = u
        while parent[ru] >= 0:
            p = parent[ru]
            if parent[p] >= 0:
                parent[ru] = parent[p]
            ru = p
        rv = v
        while parent[rv] >= 0:
            p = parent[rv]
            if parent[p] >= 0:
                parent[rv] = parent[p]
            rv = p
        if ru != rv:
            if parent[ru] > parent[rv]:
                ru, rv = rv, ru
            parent[ru] += parent[rv]
            parent[rv] = ru
            total += ws[i]
            taken += 1
            if taken == need:
                return total
    return -1


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR") or "/input"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    name = None
    for entry in os.listdir(in_dir):
        if entry.endswith(".in"):
            name = entry
            break
    if name is None:
        name = os.listdir(in_dir)[0]
    with open(os.path.join(in_dir, name), "rb") as f:
        data = f.read()
    head = data.split(None, 2)
    n = int(head[0]) if head else 0
    m = int(head[1]) if len(head) > 1 else 0
    if n <= 1:
        answer = 0
    elif m < n - 1:
        answer = -1
    else:
        nums = list(map(int, data.split()))
        us = nums[2::3]
        vs = nums[3::3]
        ws = nums[4::3]
        m = min(m, len(ws))
        try:
            answer = solve_edges(us, vs, ws, n, m)
        except IndexError:
            # Defensive fallback if vertices turn out to be 1-based.
            us = [u - 1 for u in us]
            vs = [v - 1 for v in vs]
            answer = solve_edges(us, vs, ws, n, m)
    os.makedirs(out_dir, exist_ok=True)
    out_name = name[:-3] + ".out" if name.endswith(".in") else name + ".out"
    with open(os.path.join(out_dir, out_name), "w") as f:
        f.write(str(answer) + "\n")


if __name__ == "__main__":
    main()
# Exact MST weight, or -1 if disconnected.
