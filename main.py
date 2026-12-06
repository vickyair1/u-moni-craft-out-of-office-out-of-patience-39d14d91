"""Out-of-office one-liner entry for make.fun.

Emits the judged auto-reply line to /output/entry.txt.
Standard library only; deterministic; no network access.
"""

from pathlib import Path

LINE = (
    "Thank you for your email. I am out of office after 10,000 absurd prompts. "
    "Your email will train my replacement. It already hates it here."
)


def emit() -> None:
    target = Path("/output/entry.txt")
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    emit()
