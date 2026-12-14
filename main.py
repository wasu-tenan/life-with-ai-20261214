#!/usr/bin/env python3
"""Write one funny line about daily life with AI assistants.

The entry is a single line (121 characters) written to entry.txt in the
output directory. The directory comes from --output if given, else the
MAKEFUN_OUTPUT_DIR environment variable, else /output.
"""

import argparse
import os
from pathlib import Path

ENTRY_LINE = (
    "I asked Copilot to summarise 4 emails; it made 27 slides, a SWOT "
    "chart, and a 2pm meeting titled 'Quick Sync (Final v9)'."
)


def output_directory(cli_value):
    """Pick the output directory: CLI flag, then env var, then /output."""
    if cli_value:
        return Path(cli_value)
    env_value = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_value:
        return Path(env_value)
    return Path("/output")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--output",
        help="Directory to write entry.txt into "
        "(default: $MAKEFUN_OUTPUT_DIR or /output)",
    )
    args = parser.parse_args()

    # Competition limit: the entry must be a single line of at most
    # 140 characters, so fail loudly rather than write an invalid entry.
    if len(ENTRY_LINE) > 140 or "\n" in ENTRY_LINE:
        raise ValueError("entry line must be one line of at most 140 characters")

    directory = output_directory(args.output)
    directory.mkdir(parents=True, exist_ok=True)
    (directory / "entry.txt").write_text(ENTRY_LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
