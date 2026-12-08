"""Daily Solana Research Formula -- make.fun entry b371.

Writes the formula text to $MAKEFUN_OUTPUT_DIR/entry.txt.
Pure stdlib; deterministic; no network.
"""

import os
import sys

FORMULA = (
    "06:00 UTC cron: 1) Ingest Pyth SOL/USD, Birdeye 24h volume, "
    "Helius whale transfers >$500k, Dune active addresses, LunarCrush "
    "sentiment; retry 3x/60s per feed, skip and flag any still down. "
    "2) GPT-4o-mini scores 0-10: 24h move >1.5x 7d ATR, whale net flow "
    ">$1M/24h, sentiment z>2. 3) Alert only if score>=7 AND 2 of 3 signals "
    "agree; else log and stay silent. 4) Telegram #sol-alerts; "
    "score>=9 or whale>$2M pages PagerDuty; dedup key signal+asset, "
    "6h cooldown. 5) Quiet day: 18:00 UTC heartbeat 'no signal'. "
    "429 backoff, $5/day cost cap; any failure pages on-call."
)


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        print("MAKEFUN_OUTPUT_DIR is not set", file=sys.stderr)
        return 1
    os.makedirs(out_dir, exist_ok=True)
    text = FORMULA.strip()
    if not (1 <= len(text) <= 600):
        print(f"formula length {len(text)} outside 1-600", file=sys.stderr)
        return 1
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
