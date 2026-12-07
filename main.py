"""One-line entry: Do You Fear Quantum? One Line, One Reason.

Writes a single line answering yes/no on fearing quantum computers
breaking something relied on, with one concrete technical reason.
Stdlib only. Output goes to $MAKEFUN_OUTPUT_DIR/entry.txt when set,
otherwise /output/entry.txt.
"""

import os

LINE = (
    "Yes \u2014 Shor's algorithm will break the RSA-2048 protecting my "
    "archived medical records, harvested now and decrypted later once "
    "~4,000 logical qubits arrive, well inside their 25-year retention."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
