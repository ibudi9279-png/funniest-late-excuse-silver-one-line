#!/usr/bin/env python3
"""Write one short excuse for being late to $MAKEFUN_OUTPUT_DIR/entry.txt.

Candidate selection: about ten excuses were drafted (cat-as-landlord, toddler
hid a shoe, keys in the fridge, elevator gossip, grandma's IT department,
barista renamed me Greg, bus-driver coffee duty, neighbour's kid promoted me,
dog adopted me, crossing-guard stop sign). The crowded premises (cat, toddler,
keys, elevator) were kept in the pool but their best versions still read like
the field. The winner keeps a familiar premise -- being handed a job you never
applied for -- and wins on execution: a specific time (8:03), an unavoidable
witness (the traffic itself), and a short closing beat where the narrator
tries to quit and is refused. It is one line a real person could actually
send, funny on first read, and short enough to land at a glance.
"""
import os
import sys

LINE = (
    "Sorry I'm late — a crossing guard handed me her stop sign at 8:03, "
    "left for coffee, and traffic refused my resignation."
)


def check(text):
    if not text.strip():
        return "blank"
    if "\n" in text or "\r" in text:
        return "not a single line"
    if text != text.strip():
        return "leading/trailing whitespace"
    if not 1 <= len(text) <= 140:
        return "length %d outside gate 1..140" % len(text)
    return None


def main():
    problem = check(LINE)
    if problem:
        print("gate guard:", problem, file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
