"""Gate checks for the 1% pickup-ghost line."""

import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from main import ENTRY_TEXT

LINE = ENTRY_TEXT


def output_text() -> str:
    subprocess.run(
        [sys.executable, "main.py"],
        cwd=str(Path(__file__).resolve().parent),
        check=True,
        capture_output=True,
        text=True,
    )
    return Path("/output/entry.txt").read_text(encoding="utf-8")


def gate_ok(text: str) -> bool:
    return 1 <= len(text) <= 140 and bool(text.strip()) and "\n" not in text


def test_line_shape() -> None:
    assert gate_ok(LINE)
    assert "1%" in LINE
    assert LINE.endswith("ghost.")


def test_program_output_matches() -> None:
    produced = output_text()
    assert produced == LINE
    assert gate_ok(produced)


if __name__ == "__main__":
    test_line_shape()
    test_program_output_matches()
    print("redo4 gate checks passed;", len(LINE), "chars")
