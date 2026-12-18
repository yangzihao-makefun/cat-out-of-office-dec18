#!/usr/bin/env python3
"""Cat's Out-of-Office.

Second draft, restructured around the cat's three
priorities: it did not agree to cover this inbox,
the human's holiday counts as abandonment, and the
only emergency contact worth naming is the neighbour
who operates the tin opener. Everything else is
somebody else's problem until the human returns.
"""

import os

LIMIT = 200  # gate cap for this bounty
PARTS = (
    "Out of office: my human is on holiday,",
    "I am on the keyboard, and all emergencies",
    "go to the neighbour with the tin opener.",
)


def text():
    line = " ".join(PARTS)
    assert len(line) <= LIMIT
    return line


def main():
    target = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(target, exist_ok=True)
    with open(os.path.join(target, "entry.txt"), "w") as handle:
        handle.write(text() + "\n")
    print(text())


if __name__ == "__main__":
    main()
