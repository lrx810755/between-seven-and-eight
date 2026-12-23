# Entry line: 158 characters, limit 160.
import os
from pathlib import Path

EXCUSE = (
    "Sorry, I stopped between 7 and 8 at 8:47 because Mrs. Alvarez "
    "pressed up and down again, and after eleven years I finally "
    "wanted someone to ask how I'm doing."
)


def main():
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(EXCUSE, encoding="utf-8")


if __name__ == "__main__":
    main()
