"""Entry for make.fun: Last Slice, One Line.

Writes one line to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output).
Gate: UTF-8 text, 1 to 140 characters, not only white space.

Candidates compared in this session against the judge brief, in
order: (1) spoken by the last slice nobody took, on subject,
(2) wit / surprise, (3) one voice with the punch at the end,
(4) concrete box / fridge detail, (5) freshness (no stock cheese,
cold or nobody-loves-me angle unless twisted).

A (selected, 138 chars): "Seven slices were taken under the lid;
  I saw everything, so I'm in fridge witness protection behind
  the pickles until 2 a.m. regret talks." The witness-protection
  twist is not guessable from the setup, the lid / fridge /
  pickles give the night concrete texture, and the punch lands
  last: "regret talks" doubles as the witness finally talking.
B (rejected, 134 chars): "Seven got chosen at dinner; I got
  chosen for later - fridge, third shelf, behind the pickles,
  on standby for somebody's 2 a.m. regret." (the pre-open draft,
  re-evaluated) Concrete and clear, but "chosen for later" is
  predictable, so criterion (2) trails A.
C (rejected, 139 chars): the lid slammed like a gavel, then
  fridge-light interrogations until a 2 a.m. conscience calls.
  Vivid, but two courtroom images compete and the voice is less
  single, so (3) trails A.
D (rejected, 141 chars, also over the gate as drafted): "saving
  me for later" behind the pickles until regret gets hungry.
  On subject, but it trails off descriptively with no twist,
  so (2) and (3) trail A.
"""

import os

LINE = (
    "Seven slices were taken under the lid; I saw everything, "
    "so I'm in fridge witness protection behind the pickles "
    "until 2 a.m. regret talks."
)


def check(text: str) -> None:
    """Guard the sealed gate locally: UTF-8, 1..140 chars, one line."""
    assert 1 <= len(text) <= 140, "entry must fit the 140 character gate"
    assert text.strip(), "entry must not be blank"
    assert "\n" not in text, "entry must be a single line"
    assert "witness protection" in text and "pickles" in text, "theme anchors missing"


def main() -> None:
    check(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    with open(path, encoding="utf-8") as fh:
        written = fh.read()
    assert written == LINE + "\n", "read-back differs from the line"
    check(written.strip())


if __name__ == "__main__":
    main()
