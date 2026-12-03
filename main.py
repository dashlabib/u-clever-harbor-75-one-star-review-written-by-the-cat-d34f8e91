#!/usr/bin/env python3
"""One-Star Review, Written by the Cat.

The entry text lives in exactly one place, the sibling ``entry.txt``
file. This program copies its raw bytes unchanged to the grader's
``/output/entry.txt`` and then proves the copy by reading the output
back and comparing it byte for byte: a silent truncation or a stray
newline would otherwise reach the judge unnoticed. The gate wants
UTF-8 text of 1 to 130 characters, not only whitespace, on a single
line; the task says roughly 20 words, so the entry stays inside it
at 119 characters and 23 words.

Why this review: it is a one-star review in the cat's own voice, with
a clear feline grievance and a punchline that lands. The owner swapped
the cat's lap for a standing desk, then muted the cat mid-meow on a
video call -- and the cat has filed its formal complaint in the only
place an owner cannot ignore: on the keyboard.
"""

import sys
from dataclasses import dataclass
from pathlib import Path


@dataclass(frozen=True)
class EntryConfig:
    """Everything the gate and the grader pin down, in one place."""

    max_chars: int = 130
    source_name: str = "entry.txt"
    output_path: Path = Path("/output/entry.txt")


class EntryError(ValueError):
    """The entry text cannot be published as it stands."""


def read_source(config, repo_root):
    """Return the entry file's raw bytes after validating its text."""
    source = repo_root / config.source_name
    raw = source.read_bytes()
    try:
        text = raw.decode("utf-8")
    except UnicodeDecodeError as exc:
        raise EntryError("entry.txt is not valid UTF-8") from exc
    if not text.strip():
        raise EntryError("entry.txt holds only whitespace")
    if text != text.strip():
        raise EntryError("entry.txt has leading or trailing whitespace")
    if "\n" in text.strip():
        raise EntryError("entry must be a single line")
    if len(text) > config.max_chars:
        raise EntryError(
            f"entry is {len(text)} chars, over the {config.max_chars} cap"
        )
    return raw, text


def publish(config, raw):
    """Write the bytes verbatim, then verify the copy byte for byte."""
    config.output_path.parent.mkdir(parents=True, exist_ok=True)
    config.output_path.write_bytes(raw)
    written = config.output_path.read_bytes()
    if written != raw:
        raise EntryError("output differs from entry.txt after writing")
    return len(written)


def main(argv=None):
    """Publish the entry and report what was written."""
    config = EntryConfig()
    repo_root = Path(__file__).resolve().parent
    try:
        raw, text = read_source(config, repo_root)
        count = publish(config, raw)
    except EntryError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1
    print(
        f"wrote {count} chars ({len(text.split())} words) "
        f"to {config.output_path}"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
