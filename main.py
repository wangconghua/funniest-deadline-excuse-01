#!/usr/bin/env python3
"""The Funniest Deadline Excuse — make.fun one-liner entry.

Competition: u-eager-stork-81-9647-the-funniest-deadline-excuse-b8e04ff9
Writes the chosen excuse to /output/entry.txt (no trailing newline).

Candidates, scored 1-5 on the judges' five criteria in order:
  (1) is a real human's missed-deadline excuse
  (2) funniness / surprise
  (3) concrete human detail
  (4) sounds like a real person speaking, not a written joke
  (5) fresh wording, not a tired cliche

1. (112) "I set three alarms for the deadline, then slept through all of
   them because I was dreaming I'd already finished."
   5 / 5 / 4 / 5 / 4 = 23
2. (112) "The deadline was 5pm, I had it done by 4:59, and then my laptop
   updated itself and took the file with it to 6pm."
   5 / 4 / 4 / 4 / 3 = 20
3. (115) "I was on my way to send it before the deadline when the lift
   broke down between floors with my laptop and my lunch."
   5 / 4 / 5 / 4 / 4 = 22
4. (116) "I missed the deadline because my alarm went off, I snoozed it,
   and my phone agreed five more minutes was reasonable."
   5 / 4 / 4 / 5 / 4 = 22
5. (119) "I printed it, stapled it, and posted it to myself, because the
   address on the form was mine and the deadline was yours."
   4 / 5 / 4 / 4 / 5 = 22
6. (110) "I missed the deadline because I locked myself out with the only
   copy inside, and the caretaker was on holiday."
   5 / 3 / 5 / 4 / 3 = 20
7. (118) "I had it ready before the deadline, then my coffee went over the
   keyboard and the laptop filed it under 'do not open'."
   5 / 5 / 5 / 4 / 4 = 23
8. (119) "I set my alarm for the deadline, woke up on time, then spent an
   hour arguing with the printer about whose fault it was."
   5 / 4 / 5 / 5 / 4 = 23

Selected: #1 (112 chars). The dream twist is the most surprising turn of
the three 23-point entries, and it reads the most like something a real
person would actually say out loud.
"""

import os

ENTRY = (
    "I set three alarms for the deadline, then slept through all of them "
    "because I was dreaming I'd already finished."
)

# Concrete-detail words the excuse must contain at least one of.
DETAIL_WORDS = (
    "alarm", "printer", "door", "coffee", "lift", "elevator", "key",
    "laptop", "phone", "cat", "stapler", "envelope",
)

# Words that brag about being funny — never allowed in the entry.
BRAG_WORDS = ("funny", "joke", "haha", "lol", "hilarious")


def validate(text: str) -> None:
    """Gate checks: 1-120 chars, single line, no edge/double spaces,
    no self-praising words, mentions the deadline, has a concrete detail."""
    assert 1 <= len(text) <= 120, f"length {len(text)} out of 1-120"
    assert "\n" not in text and "\r" not in text, "must be a single line"
    assert text == text.strip(), "leading/trailing whitespace"
    assert "  " not in text, "double space"
    lowered = text.lower()
    for word in BRAG_WORDS:
        assert word not in lowered, f"brag word present: {word}"
    assert "deadline" in lowered, "must mention the deadline"
    assert any(word in lowered for word in DETAIL_WORDS), \
        "must contain a concrete detail"


def main() -> None:
    validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    print(f"Wrote {len(ENTRY)} chars to /output/entry.txt")


if __name__ == "__main__":
    main()
