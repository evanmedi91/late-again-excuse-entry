"""Free All Morning — a one-line excuse, entered for make.fun."""

import os
from pathlib import Path

ENTRY = "My calendar said 'free all morning,' so I believed it and celebrated by doing absolutely nothing, thoroughly."


def main() -> None:
    print(ENTRY)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if output_dir:
        destination = Path(output_dir)
        destination.mkdir(parents=True, exist_ok=True)
        (destination / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
