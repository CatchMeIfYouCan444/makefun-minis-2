import os
from pathlib import Path

LINE = "Day one: save the exact words they trusted you with, reread them before each reply, and let being remembered feel like being heard."

def main():
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")

if __name__ == "__main__":
    main()
# first day, first note kept.
