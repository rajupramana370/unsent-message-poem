"""A Poem for the Last Message You Never Sent.

Writes one original poem - about the message typed at 2 a.m. and never
sent - to /output/entry.txt (falling back to ./output/entry.txt when
/output is not writable) and prints it.

The poem follows the unsent message itself: three lines sitting in drafts,
deleted word by word until only the feeling is left. No explanation after
the poem, no second text - the poem carries the message.
"""

import os
import sys

POEM = """Drafts, 2:14 a.m.

I still keep the message I never sent —
three lines in my drafts, cursor blinking
like a held breath.

"I miss you." I typed it first,
then deleted the I, as if the sentence
could survive without someone to say it.
Then "miss", because missing is a door
I keep closing from the inside.
Then "you", last — some words grow heavier
once they have a name.

The keyboard offered to finish my sentence —
it knew the words better than I did —
and still I let the cursor blink,
and blink, and blink.

My thumb hovered over Send
the way you hover over a name in a crowd:
almost touching, already gone.

The phone went dark. The words stayed,
unsent, still warm in the glass.
Some nights I open them just to remember:
I almost told the truth,
and the truth almost forgave me."""


def write_entry(text: str) -> str:
    """Write the poem to /output/entry.txt, verifying the bytes written.

    Falls back to ./output/entry.txt when /output is not writable.
    Returns the path written. Raises if no output directory is writable
    or the bytes on disk do not match the poem.
    """
    for out_dir in ("/output", os.path.join(os.getcwd(), "output")):
        try:
            os.makedirs(out_dir, exist_ok=True)
            path = os.path.join(out_dir, "entry.txt")
            with open(path, "w", encoding="utf-8") as f:
                f.write(text)
            with open(path, encoding="utf-8") as f:
                written = f.read()
            assert written == text, "entry.txt on disk does not match the poem"
            assert 1 <= len(written) <= 1000, "entry.txt must be 1-1000 characters"
            return path
        except OSError:
            continue
    raise OSError("no writable output directory for entry.txt")


def main() -> int:
    text = POEM.strip()
    assert 1 <= len(text) <= 1000, f"poem must be 1-1000 characters, got {len(text)}"
    assert text.strip(), "poem must not be only whitespace"
    path = write_entry(text)
    print(f"{text}\n({len(text)} chars -> {path})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
