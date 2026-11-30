"""Pets Complain: One Line, One Laugh — entry program.

The joke's angle: a cat's classic move — strolling across the laptop
keyboard mid-video-call — told from the cat's side. The human apologizes
to the screen for the cat, as if the cat were the rude party crashing a
meeting, when from the cat's point of view the warm laptop was clearly
put there for sitting on. The twist is the reversal of blame: the pet is
treated as the interruption, while the human is the one who arranged the
whole scene. One tight line, no setup, in the cat's voice.
"""

import os

# The single complaint line, written in the cat's voice.
LINE = "He apologizes to his laptop every time I walk across it, like I'm the one interrupting his meeting."

MAX_CHARS = 140


def main() -> None:
    text = LINE
    # Gate: 1 to 140 UTF-8 characters, not only whitespace.
    assert 1 <= len(text) <= MAX_CHARS, f"line is {len(text)} chars, must be 1-140"
    assert text.strip(), "line must not be only whitespace"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"Wrote {len(text)} chars to {path}")


if __name__ == "__main__":
    main()
