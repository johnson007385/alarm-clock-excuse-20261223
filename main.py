"""Alarm Clock Excuse — make.fun one-line entry.

Gate: 1-160 characters of English in /output/entry.txt, one line,
no links. The judge wants the alarm clock's own guilty voice, a
sharp twist, and concrete detail.

So the clock confesses to the exact crime in the brief — it hit
snooze on itself — with a specific wake-up time, 8:47, and spreads
the shame to its owner for the final twist.
"""

import os

EXCUSE = (
    "I didn't oversleep — I hit snooze on myself "
    "and woke up at 8:47, ashamed of both of us."
)


def deliver(text):
    """Write the excuse where the grader looks, with a local fallback."""
    if os.path.isdir("/output") and os.access("/output", os.W_OK):
        path = "/output/entry.txt"
    else:
        os.makedirs("output", exist_ok=True)
        path = os.path.join("output", "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text + "\n")


if __name__ == "__main__":
    deliver(EXCUSE)
    print(EXCUSE)
