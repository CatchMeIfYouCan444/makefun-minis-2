import os
from pathlib import Path

LINE = "Your session has expired. You've officially been ghosted by a website \u2014 please log in again so it can forget you all over again, on purpose this time."

def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")

if __name__ == "__main__":
    main()
# session expired, dignity pending forever
