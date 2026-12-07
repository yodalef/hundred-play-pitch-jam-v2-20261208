# The Hundred-Play Pitch Jam
# An original game pitch in exactly four lines: name, hook, core loop, replay reason.
# Revision: the replay reason is now cumulative (the train grows) instead of a shuffle.
# Each run the train gains a car, so the world itself is the draw back.
import os

TEXT = """Last Train Home
You are the last conductor on a train that only runs after midnight, and every passenger is someone who missed their stop in life.
In the first thirty seconds you punch a ticket, open a door, and choose which passenger gets off at the next station, knowing the train forgets the ones you leave behind.
Each run adds a car from a different decade, so the train grows longer, the stories tangle, and the final stop keeps moving further away."""
LIMIT = 800

def entry():
    text = TEXT.strip()
    assert text, "entry text must not be empty"
    assert len(text) <= LIMIT, f"entry text is {len(text)} chars, over limit {LIMIT}"
    assert len(text.splitlines()) == 4, "entry must be exactly four lines"
    return text

def main():
    text = entry()
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text + "\n")

if __name__ == "__main__":
    main()
