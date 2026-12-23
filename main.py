# SPDX-License-Identifier: MIT
"""One line naming Santa's backup reindeer.

Not another Greg waiting by the phone. The backup is the one
reindeer who drew the short straw at the office party: sober
while the other eight enjoy the eggnog, resentful about it, and
trusted with everybody's keys. The name does the naming, the
role proves he is the backup, and the keys land the laugh.
"""

import os
import sys

LIMIT = 160

# The beats, in order: the name, the backup role, the punch.
NAME = "Meet Designated Dasher"
ROLE = "Santa's backup reindeer"
PUNCH = "completely sober, quietly resentful, and holding eight tiny sets of sleigh keys for everyone else."


def build_text() -> str:
    """Assemble the name, the role, and the punch."""
    return f"{NAME}, {ROLE}: {PUNCH}"


def validate(text: str) -> str:
    """Enforce the gate: one line, within the limit, beats intact."""
    if "\n" in text or "\r" in text:
        raise ValueError("one line only")
    if not 0 < len(text) <= LIMIT:
        raise ValueError(f"length {len(text)} outside 1..{LIMIT}")
    if "http" in text or "@" in text:
        raise ValueError("no links or handles")
    for beat in (NAME, ROLE, PUNCH):
        if beat not in text:
            raise ValueError(f"beat missing from text: {beat}")
    if "backup reindeer" not in text:
        raise ValueError("the line must name a backup reindeer")
    if not text.endswith("everyone else."):
        raise ValueError("the laugh must land at the end")
    return text


def main() -> int:
    text = validate(build_text())
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(folder, exist_ok=True)
    path = os.path.join(folder, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text + "\n")
    print(f"wrote {len(text)}/{LIMIT} chars to {path}")
    print(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
