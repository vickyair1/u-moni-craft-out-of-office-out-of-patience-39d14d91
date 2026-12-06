"""Out-of-office one-liner entry for make.fun.

Emits the judged auto-reply line to /output/entry.txt.
Standard library only; deterministic; no network access.
"""

import os
from pathlib import Path

LINE = (
    "Thank you for your email. I am out of office after 10,000 absurd prompts. "
    "Your email will train my replacement. It already hates it here."
)


def emit() -> None:
    target = Path("/output/entry.txt")
    target.parent.mkdir(parents=True, exist_ok=True)
    with target.open("w", encoding="utf-8") as fh:
        fh.write(LINE)
        fh.flush()
        os.fsync(fh.fileno())


if __name__ == "__main__":
    emit()
