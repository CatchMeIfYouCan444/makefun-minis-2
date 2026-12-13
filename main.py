import os

# Bidirectional BFS where each frontier is one Python int used as a bitset:
# expanding a whole BFS layer is a few big-int shifts/ands in C, instead of
# a Python loop over every cell. Rows are padded with a wall bit on each
# side (width W = C + 2) so left/right shifts can never wrap to another row.
# The two searches expand one layer at a time in turn; the first time a new
# frontier touches the other frontier, da + db + 1 is the exact shortest
# path (any shorter path would have made the visited sets meet earlier).

TABLE = b"\x31" * 35 + b"\x30" + b"\x31" * 220  # '#' -> '0', everything else -> '1'

in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
name = next(n for n in os.listdir(in_dir) if n.endswith(".in"))
with open(os.path.join(in_dir, name), "rb") as f:
    toks = f.read().split()

answers = []
idx = 1
for _ in range(int(toks[0])):
    rows_n = int(toks[idx])
    cols = int(toks[idx + 1])
    idx += 2
    rows = toks[idx:idx + rows_n]
    idx += rows_n
    width = cols + 2
    grid = b"".join(rows)
    sr, sc = divmod(grid.find(83), cols)  # 'S'
    er, ec = divmod(grid.find(69), cols)  # 'E'
    open_mask = 0
    shift = 1
    for row in rows:
        open_mask |= int(row.translate(TABLE), 2) << shift
        shift += width
    fa = 1 << (sr * width + cols - sc)
    fb = 1 << (er * width + cols - ec)
    rema = open_mask ^ fa
    remb = open_mask ^ fb
    da = db = 0
    ans = -1
    while True:
        fa = ((fa << 1) | (fa >> 1) | (fa << width) | (fa >> width)) & rema
        if fa & fb:
            ans = da + db + 1
            break
        if not fa:
            break
        rema ^= fa
        da += 1
        fb = ((fb << 1) | (fb >> 1) | (fb << width) | (fb >> width)) & remb
        if fb & fa:
            ans = da + db + 1
            break
        if not fb:
            break
        remb ^= fb
        db += 1
    answers.append(ans)

with open(os.path.join(out_dir, name[:-3] + ".out"), "w") as f:
    f.write("\n".join(map(str, answers)) + "\n")
