#!/usr/bin/env python3
"""Viral AI One-Line Jokes entry.

Writes one original one-line joke to /output/entry.txt. The joke must be
a single line under 280 characters; it is written verbatim, with no
trailing newline, so the entry file contains exactly the joke text.
"""

from pathlib import Path

JOKE = (
    "My phone's screen time report is the only honest performance review "
    "I've ever received, and it fires me every Monday."
)

OUTPUT_PATH = Path("/output/entry.txt")
MAX_CHARS = 280


def write_entry(joke: str, output_path: Path = OUTPUT_PATH) -> Path:
    """Write *joke* to *output_path* and verify the result.

    Creates the output directory if needed, writes the joke as a single
    line with no trailing newline, then reads the file back and asserts
    it matches the expected text exactly.
    """
    if len(joke) > MAX_CHARS:
        raise ValueError(
            f"joke is {len(joke)} characters, over the {MAX_CHARS} limit"
        )
    if "\n" in joke:
        raise ValueError("joke must be a single line")

    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(joke, encoding="utf-8")
    # The grader reads the output as a different user, so the file must
    # be world-readable (mode 0644); the default umask may leave it 0660.
    output_path.chmod(0o644)

    written = output_path.read_text(encoding="utf-8")
    if written != joke:
        raise RuntimeError(
            f"verification failed: file content does not match the joke "
            f"({len(written)} chars written, {len(joke)} expected)"
        )
    return output_path


def main() -> None:
    path = write_entry(JOKE)
    print(f"wrote {len(JOKE)}-char joke to {path}")


if __name__ == "__main__":
    main()
