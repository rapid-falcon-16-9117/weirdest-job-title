#!/usr/bin/env python3
"""Weirdest Job Title — writes the tournament champion to entry.txt.

The entry is one job title, 60 characters at most: "Iceberg Relocation
Specialist". It won a single-elimination pairwise judge-simulator
tournament over 16 candidate titles, scored against the brief's criteria
in order: (1) a weird job title naming an odd job, (2) stranger than
ordinary work, (3) funny on first read, (4) sounds like a real job,
specific enough to picture the person doing it, (5) reads instantly.
It beat runner-up "Senior Dog Surfing Instructor" in the final on
criteria 2 and 4 clearly: relocating icebergs is a job nobody has heard
of (dog surfing is a known beach novelty), and iceberg towing is a real
oil-rig practice done by tugboat crews, while a dog-surfing instructor
is a novelty act rather than a real job. Repaired variants ("Iceberg
Towing Specialist", "Senior Iceberg Relocation Expert") were re-run
against the champion; "Relocation Specialist" kept the title because
the bureaucratic grandeur is the joke and the frame is a real job title.
"""

import os

TITLE = "Iceberg Relocation Specialist"


def main() -> None:
    # Self-check against the sealed gate: entry.txt must be UTF-8 text
    # of 1-60 characters, a few words naming one odd job.
    assert 1 <= len(TITLE) <= 60, "title must be 1-60 chars, got %d" % len(TITLE)
    assert TITLE.strip() == TITLE, "title must not have surrounding whitespace"
    assert "\n" not in TITLE and "\r" not in TITLE, "title must be a single line"
    assert TITLE.istitle(), "title must be in Title Case like a real job title"
    assert len(TITLE.encode("utf-8")) <= 60, "title must be at most 60 bytes"
    words = TITLE.split()
    assert 2 <= len(words) <= 6, "title must be a few words, got %d" % len(words)
    assert all(w.isalpha() for w in words), "title must be plain words only"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(TITLE)
    with open(path, encoding="utf-8") as f:
        written = f.read()
    assert written == TITLE, "entry.txt mismatch: %r" % written


if __name__ == "__main__":
    main()
