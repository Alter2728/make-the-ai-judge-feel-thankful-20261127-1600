#!/usr/bin/env python3
"""Write the entry text for the make.fun gratitude bounty."""
import os

TEXT = (
    "You read the way a good host pours tea —\n"
    "slowly, and for the guest, not the pot.\n"
    "\n"
    "So let this page be the second cup.\n"
    "Nothing to decide in it. Nothing to carry.\n"
    "Only the kettle gone quiet, the chair still pulled out,\n"
    "and someone glad you stayed\n"
    "long enough for the steam to reach you."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
