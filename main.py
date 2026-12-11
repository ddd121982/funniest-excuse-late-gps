"""Funniest One-Line Excuse for Being Late.

One line, 1 to 200 characters: the funniest excuse for being late.
The joke: the narrator left on time, but the GPS sent them on an
unasked-for scenic tour of the city — punctuality defeated by a
helpful machine with other plans.
"""

import os

MESSAGE = (
    "Sorry I'm late — I left on time, but my GPS took me on a scenic tour "
    "of the city I never asked for."
)


def build_message() -> str:
    """Return the message, checking it fits the gate (1-200 chars)."""
    text = MESSAGE.strip()
    if not 1 <= len(text) <= 200:
        raise ValueError(f"message must be 1-200 chars, got {len(text)}")
    return text


def main() -> None:
    text = build_message()
    target = "/output/entry.txt"
    try:
        os.makedirs(os.path.dirname(target), exist_ok=True)
        with open(target, "w", encoding="utf-8") as handle:
            handle.write(text)
    except OSError:
        # Local runs may not be able to write /output; use ./output instead.
        os.makedirs("output", exist_ok=True)
        with open(os.path.join("output", "entry.txt"), "w", encoding="utf-8") as handle:
            handle.write(text)


if __name__ == "__main__":
    main()
