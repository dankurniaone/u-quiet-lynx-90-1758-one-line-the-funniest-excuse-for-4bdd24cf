import os
from pathlib import Path

LINE = (
    "A stranger carrying a three-tier wedding cake and I spent 12 minutes trapped "
    "in a revolving door, both refusing to be the reason it died."
)


def write_entry(directory: Path) -> None:
    try:
        directory.mkdir(parents=True, exist_ok=True)
        (directory / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    except OSError:
        pass


def main() -> None:
    paths = []
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        paths.append(Path(env_dir))
    paths.append(Path("/output"))
    paths.append(Path("./output"))
    for path in paths:
        write_entry(path)
    print(LINE)


if __name__ == "__main__":
    main()
