"""Best AI Shorts Formula -- Lock Hook, Caption & Retention.

Writes the formula to /output/entry.txt (or $ENTRY_OUTPUT).
Stdlib only, deterministic, no network, no model calls.

The formula is 271 characters, inside the sealed gate of 1-280.
It names the hook template (opening frame, first line, open loop),
the caption system (word-by-word, style, placement, highlights),
the retention beat map (second-by-second, re-hook, payoff ending),
the tool chain with exact settings, applies it beat by beat to the
example Short "I Let My AI Farm a Testnet While I Slept", and ends
with how the three locks carry across a series.
"""

import os

FORMULA = (
    "0-2s: $0 testnet, voice 'My AI farmed while I slept.' "
    "Captions word-by-word, bold white, green $s, bottom. "
    "3-14s: 3 wins, 1 line each; 15-21s: the loss, re-hook; "
    "22-30s: final balance, 'Same bot tomorrow?' "
    "ChatGPT/ElevenLabs/CapCut 9:16 30fps. "
    "Same locks, new coin daily."
)

MAX_LENGTH = 280


def main() -> None:
    assert 1 <= len(FORMULA) <= MAX_LENGTH, (
        f"formula must be 1-{MAX_LENGTH} characters, got {len(FORMULA)}"
    )
    assert FORMULA == FORMULA.strip(), "formula must be a single trimmed line"
    assert "\n" not in FORMULA, "formula must be one line"
    assert FORMULA.isascii(), "formula must be ASCII"

    path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(FORMULA)
    print(FORMULA)
    print(f"chars={len(FORMULA)} bytes={len(FORMULA.encode('utf-8'))}")


if __name__ == "__main__":
    main()
