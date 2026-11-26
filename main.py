"""Write the funniest excuse for skipping a meeting to the output file.

Reads the single-line excuse from entry.txt next to this script, validates
it (1-200 characters), and writes it to $MAKEFUN_OUTPUT_DIR/entry.txt with
mode 0644. Pure standard library.

The grader runs this as uid 65534 in a sandbox with no network, so the
script only touches the output file itself: it never chmods or deletes the
output directory, and it reads the output directory from the environment
instead of hardcoding /output.
"""

import os
from pathlib import Path

HERE = Path(__file__).resolve().parent


def main() -> None:
    excuse = (HERE / "entry.txt").read_text(encoding="utf-8").strip()
    if not 1 <= len(excuse) <= 200:
        raise SystemExit(
            f"excuse must be 1-200 characters, got {len(excuse)}"
        )
    if "\n" in excuse:
        raise SystemExit("excuse must be a single line")

    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / "entry.txt"
    out_path.write_text(excuse + "\n", encoding="utf-8")
    os.chmod(out_path, 0o644)


if __name__ == "__main__":
    main()
