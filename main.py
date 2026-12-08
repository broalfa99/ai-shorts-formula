"""Best AI Shorts Formula — Lock Hook, Caption & Retention.

Writes the picked formula (279 chars, gate 1-280) to /output/entry.txt.
Sections: H = hook lock (first 2s), C = caption system, R = retention beat
map applied to the example Short "I Let My AI Farm a Testnet While I
Slept", T = tool chain + settings, S = series carry-over.
Stdlib only, no network.
"""

import os

FORMULA = (
    "H:0-2s alarm 06:00+blurred wallet, VO 'My AI farmed while I slept—how much?' "
    "C:word-by-word bold white low-centre, yellow $/time=payoff. "
    "R:0-2 H,2-9 02:00,9-16 03:30,16-23 05:00,23-26 fail,26-28 balance,28-30 Q? "
    "T:CapCut auto-cap,ElevenLabs,9:16 30fps. "
    "S:same H/C,new loop daily."
)


def main() -> None:
    path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    assert 1 <= len(FORMULA) <= 280, f"formula length {len(FORMULA)} outside gate 1-280"
    assert FORMULA == FORMULA.strip(), "formula must not start/end with whitespace"
    FORMULA.encode("utf-8")  # gate requires UTF-8 text
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(FORMULA)


if __name__ == "__main__":
    main()
