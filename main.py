"""Write the one-line late excuse for the make.fun entry."""

import os

EXCUSE = (
    "Sorry I'm late, a raccoon moved into my dryer at 6:40, declared it a "
    "sovereign nation, and my landlord just recognized it before I could "
    "get my work shirt back."
)


def emit() -> None:
    if not 1 <= len(EXCUSE) <= 160:
        raise ValueError("excuse must fit the 1-160 character gate")
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(folder, exist_ok=True)
    target = os.path.join(folder, "entry.txt")
    with open(target, "w", encoding="utf-8", newline="") as handle:
        handle.write(EXCUSE)


if __name__ == "__main__":
    emit()
