"""Write the one-line alarm clock review for make.fun."""

import os
from pathlib import Path

REVIEW = "★★★★☆ My alarm wakes the whole house, both neighbours and a dog three streets away. I sleep through it. Superb range."


def validate(line: str) -> None:
    if not 1 <= len(line) <= 140:
        raise ValueError(f"Expected 1–140 characters, got {len(line)}")


def write_entry(line: str) -> None:
    validate(line)
    directory = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")).absolute()
    os.makedirs(directory, exist_ok=True)
    entry = directory / "entry.txt"
    entry.write_bytes((line + "\n").encode("utf-8"))
    entry.chmod(0o644)


if __name__ == "__main__":
    write_entry(REVIEW)
