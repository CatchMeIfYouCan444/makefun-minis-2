import os

LINE = "BTC closes tomorrow at $48,417 as $145.81M in spot ETF inflows squeeze shorts into Sunday's weekly close and reclaim $48k."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()

# one line, one exact number, zero 'maybe'.
