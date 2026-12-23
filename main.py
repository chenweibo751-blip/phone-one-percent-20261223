#!/usr/bin/env python3
"""Write a dying phone's last-words excuse to entry.txt."""
import os
from pathlib import Path

ENTRY = (
    "At 20% I whispered, at 10% I begged, at 1% I'm spending my last "
    "breath telling your ex you still check their profile."
)


def output_dir() -> Path:
    env = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env:
        return Path(env)
    root_output = Path("/output")
    if root_output.is_dir() and os.access(root_output, os.W_OK):
        return root_output
    return Path("output")


def main() -> None:
    assert "\n" not in ENTRY
    assert 1 <= len(ENTRY) <= 140, len(ENTRY)
    out = output_dir()
    out.mkdir(parents=True, exist_ok=True)
    if out != Path("/output"):
        os.chmod(out, 0o755)
    target = out / "entry.txt"
    target.write_text(ENTRY + "\n", encoding="utf-8")
    os.chmod(target, 0o644)


if __name__ == "__main__":
    main()
