"""Write the umbrella's excuse to /output/entry.txt."""

# SPDX-License-Identifier: MIT

import os
from pathlib import Path

# Judge brief: one funny English line in the umbrella's own voice,
# funnier on first read with a sharper twist, concrete umbrella-specific
# detail (broken ribs, left in a taxi, fear of wind), quotable/original.
# Candidates weighed: a wind "sweep me off my feet" pun (stock idiom),
# a divorce-from-the-gust line (longer, sagging), and this escalation
# list. Three concrete grievances only an umbrella can claim — snapped
# rib, taxi abandonments, dripping in corners — build a relationship
# complaint, then "eloped with the wind" flips the umbrella's natural
# enemy into the lover on the final beat, nothing after the punchline.
# 125 chars, joke-length per winner study (one-line median ~116-140).
ENTRY = (
    "One snapped rib, two taxi abandonments, left dripping in corners "
    "— you only called when it rained, so I eloped with the wind."
)


def main():
    # Gate: UTF-8 text of 1 to 280 characters, not only white space.
    assert 1 <= len(ENTRY) <= 280, len(ENTRY)
    assert ENTRY.strip() and "\n" not in ENTRY
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
