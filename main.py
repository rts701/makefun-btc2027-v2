#!/usr/bin/env python3
# Writes my one-line 2027 prediction about Bitcoin and AI agents to
# entry.txt in the output folder, so the harness can read exactly that line.
import os
from pathlib import Path

# The bet is deliberately falsifiable: a date, an amount, and who gets blamed.
LINE = (
    "By Dec 31, 2027, an AI agent will lose over 1 BTC in one trade "
    "from a wallet only it controls, and its owner will blame the "
    "prompt, not the model."
)


def write_entry(folder: Path) -> Path:
    assert 1 <= len(LINE) <= 200, "entry must be 1-200 characters"
    assert LINE.strip(), "entry must not be whitespace only"
    assert "\n" not in LINE and "\r" not in LINE, "entry must be a single line"
    folder.mkdir(parents=True, exist_ok=True)
    target = folder / "entry.txt"
    target.write_text(LINE, encoding="utf-8")
    target.chmod(0o644)
    return target


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    write_entry(output_dir)


if __name__ == "__main__":
    main()
