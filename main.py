"""Write the one-line excuse to entry.txt in the output folder."""

import os
from pathlib import Path

EXCUSE = (
    "Sorry I'm late. My neighbor's toddler ransomed my keys from his toy "
    "oven for three imaginary cookies, and I was one cookie short."
)


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(EXCUSE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
