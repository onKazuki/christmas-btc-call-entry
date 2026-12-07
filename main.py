"""Christmas Day Bitcoin Call — entry 1.

Deterministic, stdlib-only, no network. Writes the entry text to
/output/entry.txt (1-800 chars, per the bounty spec).
"""

import os

ENTRY_TEXT = (
    "Bitcoin trades $47,267 on 7 Dec, up 6.5% on the day after a slide of "
    "over 20% from the 4 Dec high of $53,638 to $40,953 over the weekend, "
    "its lowest since January 2024. The trigger was warnings from 3 Dec "
    "that AI advances threaten encryption \u2014 a fear aimed at old wallets, "
    "not the blockchain itself, as Standard Chartered's Geoff Kendrick "
    "notes. That is why the bounce already reclaimed the 61.8% retracement "
    "of the $50,742\u2013$40,810 slide, $46,948. Two things cap Christmas: thin "
    "holiday liquidity and no fresh catalyst for a $52,000+ run. Call: "
    "$49,000 on Christmas Day, range $45,500-$51,000, 60% confidence. "
    "Wrong if BTC closes below $43,000, or a new official encryption "
    "warning lands before 25 Dec."
)


def main() -> None:
    assert 1 <= len(ENTRY_TEXT) <= 800, f"entry length {len(ENTRY_TEXT)} out of range"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY_TEXT)
    print(f"entry.txt written: {len(ENTRY_TEXT)} chars")


if __name__ == "__main__":
    main()
