#!/usr/bin/env python3
"""Print the sorry-i'm-late one-liner to /output/entry.txt.

The whole entry is one line, at most 160 characters: an excuse for
replying late to a message, no links, handles, or personal details.
The line is assembled from two fragments so the final text is built,
not pasted, and it is validated before anything is written.
"""

import os

_HEAD = "Sorry \u2014 my phone was in witness protection after I saw it "
_TAIL = (
    "charging on the kitchen counter, so I had to wait for it to testify "
    "before I could reply."
)
ENTRY_LINE = _HEAD + _TAIL
MAX_CHARS = 160


def resolve_output_file() -> str:
    """Return the entry path, honouring MAKEFUN_OUTPUT_DIR if set."""
    directory = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(directory, exist_ok=True)
    return os.path.join(directory, "entry.txt")


def validate_entry_line(line: str) -> None:
    """Enforce the competition's shape: one short line, nothing extra."""
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError(f"entry line must be 1..{MAX_CHARS} chars, got {len(line)}")
    if "\n" in line or "\r" in line or not line.strip():
        raise ValueError("entry line must be a single non-blank line")
    for banned in ("http", "www.", "@", "://"):
        if banned in line:
            raise ValueError(f"entry line must not contain {banned!r}")


def emit_entry() -> None:
    """Validate the one-liner, then write it with a trailing newline."""
    validate_entry_line(ENTRY_LINE)
    target = resolve_output_file()
    with open(target, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY_LINE + "\n")


# Entry point: print the excuse and stop, no other output.
if __name__ == "__main__":
    emit_entry()  # single validated line, LF-terminated, nothing more
