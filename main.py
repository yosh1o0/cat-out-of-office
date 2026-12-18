"""Write one funny cat out-of-office auto-reply to entry.txt."""

import os
from pathlib import Path

LINE = (
    "Auto-reply: the human is on vacation and I have been promoted to "
    "management. All requests will be reviewed after my nap, then "
    "knocked off the desk."
)


def main() -> None:
    assert 1 <= len(LINE) + 1 <= 200
    output_dir = Path(os.environ.get("ENTRY_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
