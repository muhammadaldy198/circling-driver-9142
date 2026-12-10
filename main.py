# SPDX-License-Identifier: MIT
"""Write the dying-phone entry to /output/entry.txt."""

from pathlib import Path

ENTRY_TEXT = "My phone died at 1% while I was typing 'I'm outside' — now the driver keeps circling the block, looking for a ghost."


def main() -> None:
    # ponytail: fixed single-line output; no config or generation needed.
    # Gate: /output/entry.txt must be UTF-8 text of 1 to 140 characters.
    # Pivot stays final: the reveal ends on "ghost." with nothing after it.
    output_path = Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(ENTRY_TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
