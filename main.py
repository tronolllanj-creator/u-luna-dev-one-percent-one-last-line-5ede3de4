import os
from pathlib import Path


LINE = "I’m at 1%… please stop waking me up to see if I’m dead."
DEFAULT_DIR = Path("/output")


def main():
    line = LINE
    if not (1 <= len(line) <= 159):
        raise ValueError("Line must be 1 to 159 characters long")

    directory = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", DEFAULT_DIR))
    directory.mkdir(parents=True, exist_ok=True)
    path = directory / "entry.txt"
    data = (line + "\n").encode("utf-8")
    path.write_bytes(data)

    if directory != DEFAULT_DIR:
        try:
            DEFAULT_DIR.mkdir(parents=True, exist_ok=True)
            (DEFAULT_DIR / "entry.txt").write_bytes(data)
        except OSError:
            pass

    print(f"Wrote entry to {path}")
    print(line)


if __name__ == "__main__":
    main()
