#!/usr/bin/env python3
"""BTC Tomorrow: Sharpest Price Call Wins (program/v1).

Writes a one-to-two sentence BTC call for tomorrow (2026-12-09) to
/output/entry.txt. Deterministic, stdlib only, no network, no randomness.

Thesis (built from the market snapshot embedded below, verified
2026-12-08 ~18:22 UTC):
  * BTC ~$47,456, bouncing off the $40,800 low of Dec 4/5 after a -36.7%
    one-month slide; RSI 26.6 (oversold), Fear & Greed 6-7 (extreme fear).
  * Spot ETF flows turned positive (+$214M on Dec 7) after -$1.8B outflows.
  * Catalyst: the Fed decision Wed Dec 9, 2pm ET. A 25bp hike to
    4.00-4.25% is 95-97% priced in (CME FedWatch / Polymarket), so the
    hike itself is not the mover -- the dot plot and Chair Warsh's tone
    are. A dovish signal triggers short-covering relief rally, with
    BTC futures open interest at a one-year high (~803k BTC).
  * Target $50,000: first big psychological level above Monday's high
    of $48,730. Invalidation: a daily close below $46,000, under the
    bounce base and the Dec 8 low zone.
"""
import os

# --- Market snapshot (verified 2026-12-08, sources: Finnhub/Binance,
# CoinGecko, CME FedWatch via press, Farside ETF flows) ---
PRICE = 47456          # BTC/USD ~18:22 UTC Dec 8
LOW_DEC4 = 40800        # bounce base
MONDAY_HIGH = 48730     # Dec 7 high, first resistance above
RSI = 26.6              # oversold
FEAR_GREED = 7          # extreme fear
ETF_FLOW_DEC7_M = 214   # $M net inflow after -$1,800M outflows
HIKE_PRICED_PCT = 95    # % odds of the 25bp hike

TARGET = 50000          # psychological level above Monday's high
INVALIDATION = 46000    # daily close below this kills the call


def decide() -> str:
    """Score the direction from the snapshot; long only on a clear edge."""
    bull = 0
    bull += 2 if RSI < 30 else 0            # deeply oversold
    bull += 1 if FEAR_GREED <= 10 else 0    # extreme fear = capitulation
    bull += 1 if ETF_FLOW_DEC7_M > 0 else 0  # flows turned positive
    bull += 1 if PRICE > LOW_DEC4 * 1.10 else 0  # +16% off the low
    bull += 1 if HIKE_PRICED_PCT >= 90 else 0    # hike priced in
    assert bull >= 5, "no edge, refuse a vague call"
    return "long"


def build_call() -> str:
    assert decide() == "long"
    s1 = (
        f"Tomorrow BTC rallies to ${TARGET:,}: the Fed's 25bp hike to "
        f"4.00-4.25% at 2pm ET is {HIKE_PRICED_PCT}% priced in, so a dovish "
        f"dot plot from Warsh forces shorts to cover with futures open "
        f"interest at a one-year high, igniting a relief rally off extreme "
        f"fear and the oversold bounce from ${LOW_DEC4:,}."
    )
    s2 = f"Dead on a daily close below ${INVALIDATION:,}."
    call = s1 + " " + s2
    assert 1 <= len(call) <= 400, len(call)
    assert call.count(".") >= 2
    return call


def main() -> None:
    call = build_call()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(call)
    print(call)
    print("chars:", len(call))


if __name__ == "__main__":
    main()
