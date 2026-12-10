"""Outputs the one-line expired-session notice for the make.fun bounty."""

import argparse
import os
import sys
from pathlib import Path

MAX_CHARS = 199
LINE = (
    "Session expired while you were fixing that last typo; "
    "log back in to write the worse version you'll settle for."
)


def validate_line(text: str) -> str:
    if not text.strip():
        raise ValueError("Entry line must not be empty or whitespace only.")
    if "\n" in text or "\r" in text:
        raise ValueError("Entry must be exactly one line with no line breaks.")
    if len(text) > MAX_CHARS:
        raise ValueError(f"Entry exceeds {MAX_CHARS} characters (got {len(text)}).")
    return text


def render_entry() -> str:
    return validate_line(LINE)


def resolve_output_path(explicit: str | None) -> Path | None:
    if explicit:
        return Path(explicit)
    env_output = os.environ.get("MAKEFUN_OUTPUT")
    if env_output:
        return Path(env_output)
    default_dir = Path("/output")
    if os.name != "nt" or default_dir.is_dir():
        return default_dir / "entry.txt"
    return None


def write_entry(output_path: Path, line: str) -> None:
    output_path.parent.mkdir(parents=True, exist_ok=True)
    with output_path.open("w", encoding="utf-8", newline="") as handle:
        handle.write(line)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Write and print the one-line expired-session notice."
    )
    parser.add_argument(
        "--output",
        help="Optional output file path (defaults to /output/entry.txt in Linux sandbox).",
    )
    args = parser.parse_args(argv)

    line = render_entry()
    output_path = resolve_output_path(args.output)
    if output_path is not None:
        write_entry(output_path, line)
    sys.stdout.write(f"{line}\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
