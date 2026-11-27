import os
from pathlib import Path

WORD = "sycophant"


def main() -> None:
    out_dir = Path(os.environ.get("OUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(WORD.strip(), encoding="utf-8")


if __name__ == "__main__":
    main()
