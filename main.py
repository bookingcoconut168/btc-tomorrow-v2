#!/usr/bin/env python3
"""BTC Tomorrow v2 entry: writes one fixed, deterministic BTC price call.

Call grounded on live data checked 2026-12-08 ~18:50 +08:
- BTC ~$47,500 (CoinGlass $47,512.6, -0.38% 24h; 24h range $46,045-$48,250;
  Finnhub 2026-12-07: open $46,428, high $48,766.96, low $45,867.57,
  close $47,428.06; Dec 5 quantum-crash low $40,833).
- Catalyst: FOMC decision Wed Dec 9, 2:00 PM ET - a 25bp hike to
  4.00%-4.25% is ~96% priced in (CME FedWatch: 95.6% for 25bp, 4.4% for
  50bp, 0% hold). The hike itself is priced; the swing factor is the dot
  plot - futures price a 67% chance of another hike in January, so a dot
  plot signalling no January hike is the dovish surprise that clears the
  last sellers. Levels are real: $48,767 is Dec 7's high (resistance),
  $46,045 is the 24-hour low (support).

Board analysis (round 1, we rank 278, score 618,584 of 2,489):
- The 5 above us anchor on exact, real levels ($48,767 = Dec 7 high) and
  name the dot plot as the mechanism; v1 wasted ~40% of its chars
  recapping the quantum crash and used an arbitrary $45,850 invalidation.
- v2 fixes both: no recap, breakout trigger $48,767, target $50,000,
  invalidation $46,045 (the 24h low), one coherent thesis.
"""

import os

CALL = (
    "Tomorrow BTC breaks above $48,767, yesterday's high, and runs to "
    "$50,000 as the Fed's 25bp hike — 96% priced in — lands with "
    "a dot plot signalling no January hike, clearing the last sellers left "
    "from the quantum crash. "
    "The call is dead on a daily close below $46,045, the 24-hour low."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(CALL)


if __name__ == "__main__":
    main()
