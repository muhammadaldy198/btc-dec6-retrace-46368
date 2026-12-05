#!/usr/bin/env python3
"""Write a one-line Bitcoin close prediction to the output file."""

from pathlib import Path

ENTRY = (
    "BTC closes Dec. 6 at $46,368: Friday's $41,949-$53,517 flush "
    "liquidated $3.76B and left RSI at 12.7, so reclaiming the $45,358 "
    "close should trigger covering to the 38.2% retrace; $715.6M of ETF "
    "outflows caps it below $48,000. Wrong below $42,000."
)


# The call pairs a washed-out bounce with a hard ceiling from fund flows.
def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
