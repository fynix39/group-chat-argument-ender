#!/usr/bin/env python3
"""Write the one reply that ends any group-chat argument.

The entry is a single deadpan ruling in three beats: everyone is
declared right, the case is closed, and the next reply earns a
consequence nobody in a family chat wants — Mom's four-minute voice
note on why everyone is wrong. Every side wins, every side is
implicated, and typing again is what costs you. Deterministic, no
dependencies.
"""

import os

MESSAGE = (
    "Everyone's right. Case closed. Next reply earns Mom's "
    "4-minute voice note on why we're all wrong."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(MESSAGE + "\n")


if __name__ == "__main__":
    main()
