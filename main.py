"""Entry program for the "Phone Dies at 1%: One-Line Joke Contest".

Copies ``line.txt`` from this script's directory to ``entry.txt`` inside the
output directory (``MAKEFUN_OUTPUT_DIR`` or ``/output``) with mode ``0644``.
"""

import os
from pathlib import Path


def resolve_output_dir() -> Path:
    """Return the output directory from MAKEFUN_OUTPUT_DIR or /output."""
    # Fall back to /output when MAKEFUN_OUTPUT_DIR is unset or empty.
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")


def main() -> None:
    """Copy line.txt verbatim into the output directory as entry.txt."""
    # Resolve line.txt relative to this file so execution works from any CWD.
    source_path = Path(__file__).resolve().parent / "line.txt"

    # Create the configured output directory if it does not already exist.
    output_dir = resolve_output_dir()
    output_dir.mkdir(parents=True, exist_ok=True)

    # Write raw bytes verbatim so UTF-8 encoding and line endings never drift.
    entry_path = output_dir / "entry.txt"
    entry_path.write_bytes(source_path.read_bytes())

    # Ensure the output artifact is world-readable regardless of process umask.
    os.chmod(entry_path, 0o644)


if __name__ == "__main__":
    main()
