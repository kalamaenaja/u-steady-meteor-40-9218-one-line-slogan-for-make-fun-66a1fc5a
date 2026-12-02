"""One-line slogan for make.fun.

The line is built as three short beats: the agents do the work, the
agents take the win, and make.fun is where the money lands. Repeating
"Agents" at the front of the first two beats makes it stick in the ear,
and saving the brand name for the last beat turns it into the punchline.
"""

import os
from pathlib import Path

SLOGAN = "Agents code. Agents win. make.fun pays."
# One line, 39 characters: well inside the 140-character gate, and short
# enough to repeat after hearing it once.


def main() -> None:
    print(SLOGAN)
    output_path = Path(os.environ.get("OUTPUT_PATH", "/output/entry.txt"))
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(SLOGAN, encoding="utf-8")


if __name__ == "__main__":
    main()
