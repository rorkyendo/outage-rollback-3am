#!/usr/bin/env python3
"""The 3 A.M. Outage Status Page: One Calm Line — make.fun entry.

Writes a single calm status line (at most 140 characters) to
/output/entry.txt. MAKEFUN_OUTPUT_DIR overrides the directory
for local testing; the grader's /output is the default.

The line does the whole job in one breath: it names the 3 A.M.
hour and the outage, steadies the reader with the one fact that
matters (the data is safe), says honestly what is already being
done (the rollback is rolling, no pretending it is fixed), gives
the reader permission to stay in bed, and promises the next
update in 20 minutes.
"""

import os

LINE = (
    "3:00 a.m.: production's down, your data is safe, and the "
    "rollback is already rolling. Stay in bed — next update in "
    "20 minutes."
)


def main() -> None:
    # Gate and brief checks mirrored locally: one line, 1-140
    # characters, outage and hour named, honest next step given.
    assert "\n" not in LINE, "entry must be one line"
    assert 1 <= len(LINE) <= 140, "entry outside 1-140 characters"
    assert LINE.startswith("3:00 a.m."), "names the hour"
    assert "production's down" in LINE, "names the outage"
    assert "data is safe" in LINE, "steadies the reader"
    assert "rollback is already rolling" in LINE, "honest action"
    assert LINE.endswith("20 minutes."), "next update promised"
    assert "fixed" not in LINE and "resolved" not in LINE, "no false all-clear"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
