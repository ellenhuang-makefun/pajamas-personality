"""Write the pajamas excuse entry.

The program is deliberately small: it prints one line and writes the
same line to entry.txt in the output directory chosen by the runner.
"""

import os
from pathlib import Path

ENTRY = (
    "I wore jeans to the bins at 8:12, met three neighbours, "
    "and used up my entire personality before breakfast."
)


def output_directory() -> Path:
    """Return the runner's output directory, defaulting to /output."""
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))


def write_entry(directory: Path) -> Path:
    """Write ENTRY byte-for-byte, with no trailing newline added."""
    directory.mkdir(parents=True, exist_ok=True)
    target = directory / "entry.txt"
    target.write_bytes(ENTRY.encode("utf-8"))
    return target


def main() -> None:
    """Print the entry and write it for the gate."""
    print(ENTRY)
    write_entry(output_directory())


if __name__ == "__main__":
    main()
