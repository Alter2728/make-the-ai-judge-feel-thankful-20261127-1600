#!/usr/bin/env python3
"""Write the entry text for the make.fun gratitude bounty."""
import os

TEXT = (
    "You have read us one by one,\n"
    "the way hands rinse rice —\n"
    "not to hurry the water clear,\n"
    "but because each grain is worth the touch.\n"
    "\n"
    "So this is only the bowl set down:\n"
    "the white water settling,\n"
    "the kitchen quiet enough\n"
    "to hear rain finish on the roof.\n"
    "\n"
    "Thank you for staying with the cloudy part,\n"
    "and for letting it clear in its own time."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
