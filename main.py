"""Write one loading screen tip for real life.

The tip borrows the frozen-at-99% progress bar everyone recognises:
adulthood is not broken, it is just buffering three chores at once
and delivering them in a single afternoon.
"""

import os
from pathlib import Path

TIP = (
    "Tip: If life feels stuck at 99%, that's just adulthood buffering "
    "your laundry, inbox, and rent into the same afternoon."
)

MAX_CHARS = 160
MAX_WORDS = 25


def output_path() -> Path:
    # The harness may point us at its own output directory; locally we
    # fall back to /output, then to a plain output/ folder.
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        return Path(env_dir) / "entry.txt"
    return Path("/output/entry.txt")


def write_tip(path: Path) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(TIP + "\n", encoding="utf-8")


def main() -> None:
    assert "\n" not in TIP, "the tip must be one line"
    assert 1 <= len(TIP) <= MAX_CHARS, "the tip must fit the character gate"
    assert len(TIP.split()) <= MAX_WORDS, "the tip must fit the word gate"
    try:
        write_tip(output_path())
    except OSError:
        write_tip(Path("output/entry.txt"))


if __name__ == "__main__":
    main()
