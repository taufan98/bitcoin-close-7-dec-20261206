#!/usr/bin/env python3
"""Bitcoin Closing Price on 7 December — make.fun entry.

Writes one short Bitcoin price call for the Binance BTC/USDT daily close
on 7 December 2026 to /output/entry.txt: exactly one exact price in USD
plus one sentence of concrete reasoning.

Deterministic and offline: the call is grounded in the live market as of
5 Dec 2026 ~20:50 UTC (BTC ~$43,200, day low $40,833, 4 Dec close $45,500,
RSI 11 oversold, forced selling flushed leveraged longs, US spot ETF
outflows a second straight day) and baked into the program, so the grading
sandbox (which has no network) reproduces it byte for byte.
"""

import os

CALL = (
    "Bitcoin closes 7 December at $45,937, reclaiming the 5 December "
    "session high as the oversold bounce extends after forced selling "
    "flushed leveraged longs and spot ETF outflows slowed."
)


def main() -> None:
    # The gate requires 1-240 chars of non-blank UTF-8 text; fail loudly
    # here rather than shipping an invalid entry.
    assert 1 <= len(CALL) <= 240, f"call is {len(CALL)} chars"
    assert CALL.strip(), "call must not be only whitespace"
    # The judge rewards exactly one exact price and one sentence of
    # reasoning: no range, no second guess, no hedging words.
    assert CALL.count("$") == 1, "call must hold exactly one price"
    assert CALL.count(".") == 1, "call must be exactly one sentence"
    for banned in ("roughly", "around", "between", "or ", "range"):
        assert banned not in CALL.lower(), f"hedge word in call: {banned}"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(CALL)
    print(f"Wrote {len(CALL)} chars to {path}")


if __name__ == "__main__":
    main()
