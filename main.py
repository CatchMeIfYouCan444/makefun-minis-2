import os

LINE = "refactor: renamed everything for clarity, deleted 4,000 lines nobody will miss, and the payments module now greets me by name — good morning!"


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()

# nobody asked, but the payments module knows my name now.
