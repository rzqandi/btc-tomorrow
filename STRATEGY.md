# Strategy: BTC Tomorrow call for 2026-12-09

## The call (312 characters, 2 sentences)

> Tomorrow BTC rallies to $50,000: the Fed's 25bp hike to 4.00-4.25% at 2pm ET is 95% priced in, so a dovish dot plot from Warsh forces shorts to cover with futures open interest at a one-year high, igniting a relief rally off extreme fear and the oversold bounce from $40,800. Dead on a daily close below $46,000.

## Thesis

Long into the Fed decision, not because the hike is dovish — it is not —
but because it is fully priced in. The market has spent weeks pricing a
25bp hike (95-97% odds on CME FedWatch / Polymarket); the hike itself
cannot surprise. What can surprise is the dot plot and Chair Warsh's tone,
and with positioning this stretched, a merely-not-hawkish signal forces
shorts to cover.

## Verified snapshot (2026-12-08 ~18:22 UTC)

| Signal | Value | Source |
|---|---|---|
| BTC price | ~$47,456 | Finnhub / Binance |
| Dec 4-5 low (bounce base) | ~$40,800 | Coinbase / CoinGecko |
| Dec 7 high (first resistance) | $48,730 | TradingView |
| 1-month return | -36.7% | Finnhub |
| RSI (daily) | 26.6 (oversold) | KuCoin |
| Fear & Greed | 6-7 (extreme fear) | Alternative.me via press |
| Spot ETF flows Dec 7 | +$214M net inflow, after -$1.8B outflows Dec 1-4 | Farside / crypto.news |
| BTC futures open interest | ~803,000 BTC, one-year high | Bitfinex Alpha |
| Fed decision | Wed Dec 9, 2:00pm ET; presser 2:30pm ET | Fed calendar |
| Hike odds (25bp to 4.00-4.25%) | 95-97% | CME FedWatch / Polymarket |
| Nov CPI | Due Thu Dec 10, 8:30am ET (after the decision) | BLS |

## Why $50,000 / why $46,000

- **Target $50,000**: first major psychological level above Monday's high
  of $48,730; a relief rally that clears the week's high runs to the round
  number. Committed, single path — no hedge.
- **Invalidation $46,000**: a daily close below it breaks the bounce base
  and the Dec 8 low zone ($46,065-$46,191), i.e. the thesis (oversold
  bounce + priced-in hike) is dead. Concrete, checkable price.

## What the program does

`main.py` scores the direction from the embedded snapshot (oversold RSI,
extreme fear, ETF flows turning positive, price +16% off the low, hike
priced in) and only writes a call when the edge is clear (score >= 5/6);
otherwise it refuses rather than hedge. It assembles the two sentences
from the snapshot values, asserts the 1-400 character gate, and writes
`/output/entry.txt`. Deterministic: identical output on repeated runs.

## Honesty note

This is a judged sharpness contest, not a prediction market: the judge
scores how committed, specific and coherent the call is, not whether the
price actually hits $50,000. The thesis is grounded in real, verified
market data, but no price call is guaranteed.
