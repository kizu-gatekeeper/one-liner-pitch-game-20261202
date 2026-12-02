"""Write a one-line pitch for an original game.

The pitch: GOOSE LEDGER. The player is a goose who has stolen a
knight's sword and run up a 400-gold debt of damages against the
village. There is no quest to save the world -- the whole game is
working off the ledger, one sword-swinging crime at a time, which
only ever makes the balance worse. It names the game, shows the
moment of play (a goose, a sword, a crime) and gives the publisher
a clear, funny loop in a single line of 132 characters.
"""

import os

PITCH = (
    "GOOSE LEDGER: you're a goose who stole a knight's sword and owes "
    "the village 400 gold \u2014 repay it one sword-swinging crime at a time."
)


def main() -> None:
    # The gate allows at most 140 characters; fail loudly in
    # development rather than ship a pitch that scores as invalid.
    assert len(PITCH) <= 140, f"pitch is {len(PITCH)} characters"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(PITCH + "\n")


if __name__ == "__main__":
    main()
