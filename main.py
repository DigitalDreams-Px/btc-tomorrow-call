"""BTC Tomorrow: Sharpest Price Call Wins.

Writes a one-to-two-sentence BTC call for tomorrow (Wed 9 Dec 2026) to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output).

Call authored in this session from the live tape on Tue 8 Dec 2026 ~19:00 AEDT:
BTC ~$47,560 (Coinbase spot), after bouncing off a ~$40,800 Saturday low to a
$48,764 intraday high and already fading ~4% from it; ETH and SOL lagging,
US spot ETFs shed ~$1.8B last week, and markets price a ~96% chance of a
25bp Fed hike on Dec 9. Thesis: the relief rally stalls, BTC fades.
"""

import os

# Output: writes the call to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output).
# Deterministic: the same fixed call string is written on every run.

CALL = (
    "BTC slides to $45,000 tomorrow as the post-quantum relief rally stalls "
    "below $48,764, with $1.8B of ETF outflows last week and a near-certain "
    "Fed hike on Dec 9 keeping fresh buyers away. "
    "The call is dead if BTC reclaims $48,764."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(CALL + "\n")


if __name__ == "__main__":
    main()
