#!/usr/bin/env python3
"""The Printer Finally Answers — make.fun entry.

Writes one line to /output/entry.txt: the office printer's comeback to
everyone staring at it. Deterministic, stdlib only, no network.

The line (121 characters):

    Error 0xE3: I have printed 41,209 pages for you. You have thanked me
    zero times. The jam is in tray 2. So is my patience.

Why this line: it is the printer talking, in its own flat machine logic.
It opens with its cryptic error code, then reads out its ledger — 41,209
pages printed, zero thanks received — names the jam in tray 2, and lands
the comeback in the same breath: its patience is jammed there too.
"""

import os
import sys

LINE = (
    "Error 0xE3: I have printed 41,209 pages for you. "
    "You have thanked me zero times. "
    "The jam is in tray 2. So is my patience."
)


def resolve_output_dir(argv):
    """Output dir: --output <dir>, else $MAKEFUN_OUTPUT_DIR, else /output."""
    if "--output" in argv:
        idx = argv.index("--output")
        if idx + 1 < len(argv):
            return argv[idx + 1]
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        return env_dir
    if os.path.isdir("/output"):
        return "/output"
    return os.path.join(os.getcwd(), "output")


def main(argv):
    # The bounty requires one line of 1-240 characters; enforce it at
    # runtime instead of trusting the docstring, so a later edit to LINE
    # that drifts out of range fails loudly instead of writing a bad entry.
    if not 1 <= len(LINE) <= 240:
        print(f"entry is {len(LINE)} chars, must be 1-240", file=sys.stderr)
        return 1
    out_dir = resolve_output_dir(argv)
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE)
    os.chmod(path, 0o644)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
