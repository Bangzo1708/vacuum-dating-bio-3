"""Funniest Robot Vacuum Dating Bio — replacement entry (round 3).

Bounty: u-kiencx-funniest-robot-vacuum-dating-bio-bf17872b ($2, top 3 paid).
Gate: /output/entry.txt must be UTF-8, 1-160 chars, one line, not whitespace-only.
Judge brief (in order): (1) a one-line dating-app bio the vacuum would post
about itself; (2) sounds like the vacuum wrote it — crumbs, dust bunnies,
battery dock, the sock it ate; (3) fresh joke built for this machine, turn
lands near the end; (4) flirty / self-deprecating, swipeable, not a product
description; (5) clean economical wording a friend would repeat out loud.

Three candidate variants, judged against those criteria:

V1 — "Looking for my forever charging dock: I eat crumbs, chase dust
bunnies, and I always come home. One sock went missing. No regrets."
(130 chars)
Good vacuum voice and a nice deadpan closer, but "forever charging dock"
is the most predictable dating-app framing in the field, and the joke is
spread thin across three clauses instead of landing in one turn.

V2 — "Professional crumb-eater, amateur sock thief. I circle back and I
never ghost — mainly because my battery dies first."
(117 chars)
Strongest single joke in the set: "never ghost" is dating-app native,
and the reason — the battery dies first — is a punchline only a robot
vacuum could deliver. "Circle back" is literally what the machine does.
Flirty, self-deprecating, economical, and the turn lands at the very end.

V3 — "I ate a sock once and I've grown since. Looking for someone to share
crumbs, dust bunnies, and a quiet corner to recharge with."
(127 chars)
Sweet and self-aware, but the ending is a warm sentiment rather than a
punchline, so it fails criterion 3 (the turn must land near the end).

SELECTION: V2. It scores highest on every criterion that matters most:
unmistakably vacuum-voiced (crumbs, sock, circling, battery), the freshest
joke (ghosting vs. dying battery — a dating-app fear answered by a machine
limitation), flirty without being a product description, and the punchline
is the last clause. V1 is the runner-up; V3 is the weakest closer.

EDIT 2 (genuine revision, same session): tightened "I circle back and I
never ghost" to "I circle back, I never ghost" — dropping the filler "and"
so the middle clause hits like a list, matching the economical wording the
judge rewards (criterion 5). The final line also uses "part-time sock
thief" rather than the drafted "amateur", so the opening reads as one job
title joke next to "professional crumb-eater".
"""

import os

BIO = (
    "Professional crumb-eater, part-time sock thief. "
    "I circle back, I never ghost \u2014 "
    "mainly because my battery dies first."
)


def main() -> None:
    output_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    text = BIO.strip()
    assert 1 <= len(text) <= 160, f"bio is {len(text)} chars, must be 1-160"
    assert "\n" not in text, "bio must be a single line"
    os.makedirs(os.path.dirname(output_path) or ".", exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
