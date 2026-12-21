"""Santa's Late Delivery Excuse.

Judge criteria, most important first (from kit competition.yaml):
1. One-line excuse Santa gives for a late Christmas delivery,
   plainly on topic, something he might say.
2. Makes the reader laugh: sharp twist, fresh not stale.
3. Fits the single line: short setup, fast turn, no explaining.
4. Sounds like Santa speaking: warm, frazzled or sly.
5. Clean, well-turned wording, no rude shock.
Gate: /output/entry.txt, UTF-8, 1-140 characters.
"""

import os

TITLE = "Rudolph refused to be Ring content"
GATE = 140

CANDIDATES = [
    # Winner: plainly Santa excusing a late delivery at the door (1);
    # the twist is modern and specific -- the reindeer protecting his
    # privacy from a doorbell camera (2); setup and turn in one sweep
    # (3); frazzled Santa blaming his driver, in his own voice (4);
    # clean wording (5). 72 chars, under 60% of gate.
    "Sorry I'm late: Rudolph saw your Ring camera and refused to be content.",
    # Runner-up: the polite-Santa angle is warm, but no-soliciting
    # signs are a nearer premise other entrants will reach for.
    "Ho ho, sorry: your chimney had a 'no soliciting' sign and I'm too polite to argue.",
    # Third: named elf plus audit is specific, yet it explains its
    # own gag instead of landing it.
    "Sorry, dear: Gary the elf mislabeled your house 'naughty-adjacent' and I had to audit it.",
]

LINE = CANDIDATES[0]


def check(line):
    # Revised after first run: also guard the winner against the
    # stale-gag list (traffic, weather, broken sleigh) so a future
    # edit cannot drift back to a premise the field will flood.
    stale = ("traffic", "snowstorm", "sleigh broke", "alarm clock")
    assert not any(word in line.lower() for word in stale)
    assert len(set(CANDIDATES)) == 3
    assert all(1 <= len(c) <= GATE for c in CANDIDATES)
    assert "\n" not in line and line.strip() == line
    assert "  " not in line, "clean single spacing"
    assert line.endswith(".")
    assert len(line) <= int(GATE * 0.6), "humor: under 60% of gate"
    assert 25 <= len(TITLE) <= 45


def main():
    check(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(f"{TITLE} | {len(LINE)}/{GATE}: {LINE}")


if __name__ == "__main__":
    main()
