#!/usr/bin/env python3
"""Write the funniest one-line excuse a Wi-Fi router gives for dropping a call.

The entry is one line of at most 160 characters, written to /output/entry.txt.
No network, no input files, no secrets: the line is a constant in this file.
"""

import os

MAX_LEN = 160

EXCUSE = "Sorry I dropped your call \u2014 the microwave challenged me to a duel over the 2.4 GHz band, and it fights dirty."


def main() -> None:
    line = EXCUSE.strip()
    assert 1 <= len(line) <= MAX_LEN, f"entry must be 1-{MAX_LEN} characters, got {len(line)}"
    assert line.strip() == line, "entry must not be only white space"
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(line + "\n")
    print(line)


if __name__ == "__main__":
    main()
