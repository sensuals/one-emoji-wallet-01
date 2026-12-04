#!/usr/bin/env python3
"""One Emoji for Your Wallet Today entry.

Writes exactly one emoji to entry.txt in the output directory
($MAKEFUN_OUTPUT_DIR, default /output). The emoji is locked by
pairwise judging against the live rival field; see STATE.md in
the build work directory for the duel record.

Pure Python standard library. No network, no files read, no
input: the same bytes are written on every run, with no
trailing newline.
"""

import os
import unicodedata

# Locked by the tiebreak judge (J5) after the first champion was
# taken byte-identical by a rival: a wallet that got cooked today.
# See judging-j3.md, judging-j4.md, judging-j5.md.
#
# Round 1 revision: three fresh judges re-duelled this emoji
# against the strongest visible rivals (melting face, low
# battery, toilet, skull, hole) and the clean challengers
# (backpack, see-no-evil monkey). The tiebreak judge kept the
# cooked pan: the GLM judge is more likely to catch the
# "cooked" slang for a wrecked wallet than the bagholder pun,
# and in that reading the pan beats the bar on comic hit.
# A full recheck of 1,849 rival texts found zero copies.
# See judging-r1a.md, judging-r1b.md, judging-r1c.md.
#
# Round 2 revision: the cooked pan scored exactly median in
# round 2 (rank 128 of 266, win rate 0.4986), refuting the
# slang-decode assumption. Four calibrated judges re-duelled
# the field against the live round-2 neighbours (money face,
# suffering face, bone, dark moon, dizzy face above; purse,
# scream cat, chart, ghost, ambulance below). The tiebreak
# judge locked the exploding head: a wallet blown up today
# reads in one glance as a wipeout state, funnier and more
# painfully accurate than generic melting, and it beat both
# the cooked pan and the melting-face bar in both orders.
# Duplicate evidence: 1 known copy among 1,849 rival texts,
# plus two blown-account titles in the full field of 2,992.
# See judging-r2a.md, judging-r2b.md, judging-r2c.md and
# judging-r2d.md in the round-2 check folder.
EMOJI = "🤯"


def check_gate(text):
    # House gate: UTF-8 text of 1 to 280 characters, not only
    # white space. Contest literal: exactly one emoji, nothing
    # else. One codepoint, no joiners, no modifiers, no newline.
    assert 1 <= len(text) <= 280, "entry outside 1-280 gate"
    assert text.strip(), "entry is only white space"
    assert len(text) == 1, "entry must be one codepoint"
    assert "\n" not in text, "entry must not carry a newline"
    assert unicodedata.category(text) == "So", "entry must be a symbol"
    text.encode("utf-8")


def main():
    check_gate(EMOJI)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(EMOJI)


if __name__ == "__main__":
    main()
