# SPDX-License-Identifier: MIT
"""Christmas Day Bitcoin Call entry.

Writes one tight Bitcoin outlook (781 characters) to /output/entry.txt.
Deterministic: fixed text, no network, no randomness, no timestamps,
stdlib only. Run it twice and the output bytes are identical.

Figures verified 7 Dec 2026: BTC ~$47,000 (BingX $47,029, CoinGecko $46,881,
Coinbase $46,996); $41,679 low 4 Dec and $58,900 on 3 Dec; $6.4B futures
liquidations in 48h; US spot ETF flows -$1.38B Dec MTD thru 4 Dec, -$6.2B
in Nov (Farside/TFTC); Anthropic lattice papers 30 Nov, NSA statement 2 Dec,
OpenAI denial 4 Dec; Apr 2024 halving, 3.125 BTC/block, next halving 2028.
"""

import os

ENTRY_TEXT = (
    "Bitcoin trades near $47,000 on 7 December, rebounding from a $41,679 low on 4 December "
    "after a 29% two-day collapse from $58,900 on 3 December. The fall was a leverage flush, not a "
    "protocol failure: $6.4B of futures positions were force-closed in 48 hours, US spot ETFs lost "
    "$1.38B in December through 4 December after a record $6.2B November, and a cryptography scare "
    "\u2014 Anthropic papers on 30 November, an NSA statement on 2 December \u2014 faded when OpenAI denied "
    "the rumoured breakthrough on 4 December. Supply stays tight: the April 2024 halving caps issuance "
    "at 3.125 BTC per block until 2028. Christmas Day call: $52,000, range $44,000\u2013$58,000, 55% "
    "confidence. Wrong if: ETF outflows top $500M a day again, BTC breaks below $41,679, or a real "
    "quantum threat to secp256k1 emerges."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY_TEXT)


if __name__ == "__main__":
    main()
