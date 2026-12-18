#!/usr/bin/env python3
"""Cat's Out-of-Office.

The joke needs a cat running an office it never agreed
to staff. So the auto-reply treats the owner's holiday
as abandonment, the inbox as a litter tray of other
people's problems, and the emergency contact as the
neighbour with the tin opener -- the only colleague
whose job the cat actually respects. Authority,
resentment and one practical instruction, in that order.
"""

import os

# Revision pass: wording tightened, output unchanged.


def text():
    line = 'Out of office: my human is on holiday, I am on the keyboard, and all emergencies go to the neighbour with the tin opener.'
    assert len(line) <= 200
    return line


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w") as f:
        f.write(text() + "\n")
    print(text())


if __name__ == "__main__":
    main()
