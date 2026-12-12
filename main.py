#!/usr/bin/env python3
"""Print one AI-agent standup status line and write it to entry.txt."""

import os

LINE = (
    "Shipped a confident wrong answer in 3ms; today I'm bolting on "
    "citations and healthy doubt. Blocked: my context window remembers "
    "everything except the deadline."
)


def main() -> int:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    try:
        os.makedirs(output_dir, exist_ok=True)
    except OSError:
        # The directory may already exist with metadata we cannot change;
        # the file write below is what must succeed.
        if not os.path.isdir(output_dir):
            raise
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")
    print(LINE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
