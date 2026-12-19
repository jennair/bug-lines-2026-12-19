"""See You Monday — entry for the make.fun bug-lines bounty.

Mechanism: the bug report incriminates the reporter from the first
clause — the swipe was deliberate, justified as identity checking —
then the named boss reacts in her own quoted words, turning a
private mistake into an irreversible workplace consequence. The
exact time stamp keeps it concrete and the dread lands last.
Output is 118 characters, inside the 200-character gate.
"""

import os
from pathlib import Path

TEXT = (
    "Bug: I swiped right on my boss Dana at 11:47 p.m. to check "
    'it was really her; she matched and wrote, "See you Monday."'
)


def main() -> None:
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
