import os

LINE = "Sorry I'm late — I waved back at someone who wasn't waving at me, then had to commit to a fake phone call until they left the province."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()

# the fake call got three seasons and a finale.
