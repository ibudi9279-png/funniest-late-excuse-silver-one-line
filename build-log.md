# Build log — u-silverqueen-the-funniest-one-line-excuse-for-being-c53012c9

Gate: `/output/entry.txt` UTF-8, 1–140 characters, not only whitespace.
Judge: manager who has heard every excuse; funny + believable, real voice,
readable at a glance, length for its own sake does not count.

## Candidates drafted (~10)

1. Cat asleep on lap, legally furniture until she released me at 8:47. (stock; field is full of cat landlords)
2. Toddler hid one shoe, ransomed it for two juice boxes. (stock; crowded)
3. Keys put somewhere safe, past-me won't testify. (stock; crowded)
4. Elevator stopped at every floor to gossip. (stock; crowded)
5. Grandma promoted me to her IT department at 7:58, wouldn't hang up until her printer printed this excuse. (warm, strong runner-up)
6. Barista called "Greg" twice, I answered, Greg had to finish his oat latte. (identity, but time cost unclear)
7. Bus driver made me hold his coffee while he fixed the door; I'm staff now. (identity, softer close)
8. Neighbour's 6-year-old promoted me to crossing guard, refused my resignation. (close to winner, less visual)
9. Neighbour's dog followed me home and appointed me its person. (cute, passive)
10. Crossing guard handed me her stop sign at 8:03, left for coffee, traffic refused my resignation. (winner)

## Why the winner

Familiar premise (handed a job you never applied for) won on execution, per
recent loss analysis: do not discard the stock premise, out-execute it.
Three beats — handed the sign at a specific time (8:03), she leaves for
coffee, short closing beat (traffic refused my resignation, 5 words).
The excuse gives the narrator a new job and an unavoidable witness (the
traffic itself), and the narrator acts back (tries to resign) instead of
complaining. Short: 119 characters / 121 bytes, inside the 140 gate.

## Revision

First version was 132 characters ("the crossing guard ... went to get
coffee, and traffic wouldn't accept my resignation"). Tightened to 119
characters ("a crossing guard ... left for coffee, and traffic refused my
resignation") so the closing beat lands faster, and the guard now also
rejects leading/trailing whitespace. Re-tested after the revision.

## Tests

- Two runs to separate temp dirs (`MAKEFUN_OUTPUT_DIR=<tmp> python3 -P -s main.py`): byte-identical `entry.txt`, 121 bytes, no trailing newline.
- Negative tests: guard rejects blank, 141 chars, embedded newline, padded text.
