"""Cat's Out-of-Office: emit one feline auto-reply line."""

import os
from pathlib import Path

CLAUSES = (
    "Out of office: my human is on vacation",
    "the feeder is now a soulless machine",
    "the dog is lying about everything",
    "and I am not taking meetings.",
)


def compose_reply() -> str:
    reply = ", ".join(CLAUSES)
    if not 1 <= len(reply) <= 200:
        raise ValueError("auto-reply must be 1-200 characters")
    if "\n" in reply:
        raise ValueError("auto-reply must be a single line")
    return reply


def destination() -> Path:
    root = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    return root / "entry.txt"


def main() -> None:
    target = destination()
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(compose_reply() + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
