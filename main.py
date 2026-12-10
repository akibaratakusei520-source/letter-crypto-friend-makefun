#!/usr/bin/env python3
"""Write the Letter a Friend Needs After Their First Crypto Mistake.

Writes one short, warm letter (at most 700 characters) to
/output/entry.txt. The letter names the sick, quiet feeling of a first
crypto mistake, keeps the lesson to one usable habit — slow down and
read the address, amount and approval out loud before signing — and
ends with steady encouragement: rest, write it down, come back, and do
not chase the loss tonight. Warmth over cleverness, plain spoken, from
someone who has clearly stared at a transaction hoping it would change.
"""

LETTER = """Dear friend,

I know that sick, quiet feeling after the first mistake: checking the
transaction again, hoping the number will change if you stare long
enough. It won't, and that does not make you foolish. It makes you new
at something that punishes rushing.

Keep the lesson small enough to use: before you sign, slow down and
read the address, the amount and the approval out loud. If your heart
is racing, that is not urgency. That is your cue to pause.

You paid tuition today. Do not waste it by quitting, and do not pay it
twice by chasing the loss tonight. Rest, write down what happened, and
come back steadier. I am still in your corner.

— Me"""

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 700


def main() -> int:
    import os
    import sys

    text = LETTER.strip()
    if not text:
        print("error: letter is empty", file=sys.stderr)
        return 1
    if len(text) > MAX_CHARS:
        print(f"error: letter is {len(text)} chars, over the {MAX_CHARS} limit",
              file=sys.stderr)
        return 1
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(text + "\n")
    print(f"wrote {len(text)} chars to {OUTPUT_PATH}")
    print(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
