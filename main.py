#!/usr/bin/env python3
"""The Printer's Defence — make.fun entry.

Writes one line to /output/entry.txt: the office printer's own excuse,
in the first person, for jamming five minutes before the big deadline.
Gate: UTF-8 text, 1 to 200 characters, not only white space. The line
must be family-friendly, in plain English, with no brands and no links.
Python 3, standard library only, deterministic.

Drafted against the judge's brief, in its order: really the printer's
own excuse; a real laugh on first read, with a twist; original; short
and well timed; family-friendly and clean of brands and links.

Candidates considered:
- The stock error-code joke and the "paper jam is my love language"
  line (both worn smooth by office posters; dropped as stock).
- "I didn't jam, I fainted" after three weeks of ignored low-toner
  warnings and a 200-page job (funny, but the faint is a familiar
  gag and the numbers do the work instead of the voice).
- Blinking "tray empty" since Tuesday while everyone walked past,
  then being blamed at the deadline (true to life, but it scolds
  more than it lands; the laugh is thinner than the grievance).
- Holding the last page hostage until someone refills the tray
  (a ransom joke; the printer sounds like a villain, not a
  defendant, and hostage humour sits oddly in a family-friendly line).
- v1: "I jammed five minutes before the deadline because that is the
  only time anyone in this office looks at me like I matter."
  118 characters. The attention-seeking confession is the twist, but
  "looks at me" is abstract; nothing in the scene is visible yet.

v2 line — revised after running v1: keep the confession, but put the
reader in the scene everyone recognises, standing over the machine
whispering "please, please, please" at it. The whispered plea is the
visible proof that the printer finally matters, so the excuse, the
deadline, and the punchline all land in one breath, and "In my
defence" answers the title in the printer's own voice. 152
characters, 26 words, one line — inside the gate.
"""

import os

ENTRY = (
    "In my defence, I jammed five minutes before the deadline because "
    "it's the only time you stand over me whispering "
    "'please, please, please' like I matter."
)


def main():
    # Fail loudly rather than write a line the gate would reject.
    assert 1 <= len(ENTRY) <= 200 and ENTRY.strip() and "\n" not in ENTRY
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"Wrote {path} ({len(ENTRY)} characters, {len(ENTRY.split())} words)")


if __name__ == "__main__":
    main()
