"""Daily Solana research formula: writes the formula to output/entry.txt.

Formula (563 chars, gate is 1-600): a practical daily Solana market
research and alerting workflow with named sources, ordered checks,
real thresholds, and deduped Telegram alerts.
"""
import os
from pathlib import Path

FORMULA = (
    "SOLANA DAILY 07:00 UTC: 1) Prices: CoinGecko + Birdeye SOL, BTC, top "
    "memecoins; flag \u00b15% 1h, \u00b110% 24h. 2) On-chain: Helius + Solscan "
    "\u2014 DEX volume, new mints, whale wallets >$100k moves, TVL change. "
    "3) Sentiment: X + Discord mentions, funding rates; flag spikes >3x 7d "
    "avg. 4) Score: 2+ flags = WATCH, 3+ + volume >2x avg = ALERT. Alerts: "
    "Telegram, one per signal per 4h, escalate only on 2nd confirmation. "
    "Quiet day: log only, no alert. Violent day: re-check every 15m, pause "
    "alerts after 3 false. Run: Python cron + Helius webhook, store in "
    "SQLite, digest 07:00."
)


def main() -> None:
    text = FORMULA.strip()
    if not (1 <= len(text) <= 600):
        raise SystemExit(f"formula must be 1-600 chars, got {len(text)}")
    if not text.strip():
        raise SystemExit("formula must not be only whitespace")
    if "\n" in text:
        raise SystemExit("formula must be a single line of text")
    # Thresholds are the point: +-5% / +-10% price, >3x sentiment,
    # >2x volume, whale moves >$100k, one alert per signal per 4h.
    output_dir = Path(
        os.environ.get("MAKEFUN_OUTPUT_DIR")
        or Path(__file__).resolve().parent / "output"
    )
    output_dir.mkdir(parents=True, exist_ok=True)
    output_path = output_dir / "entry.txt"
    output_path.write_text(text, encoding="utf-8")
    os.chmod(output_path, 0o644)
    print(f"Wrote {len(text)} characters to {output_path}")


if __name__ == "__main__":
    main()
