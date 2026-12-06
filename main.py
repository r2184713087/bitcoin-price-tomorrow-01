"""Entry for the make.fun bounty "Bitcoin Price Tomorrow: One Number, One Reason".

The program writes one exact Bitcoin price in USD for the Binance BTC/USDT
daily close of 7 December 2026, plus one sentence of reasoning, to
/output/entry.txt. The gate requires 1 to 280 characters of UTF-8 text.

Call basis (fresh, 2026-12-06 ~12:50 CST): BTC is trading around $44,100,
having reclaimed $44,000 after the Dec 4-5 flush from ~$59,000 down to a
$43,000 low; the Dec 6 candle so far spans $42,939-$44,556. The call is a
modest relief-bounce continuation toward the 24-hour high, not a range.

Judge brief (blind head-to-head): the more definite, more concretely
reasoned, and clearer call wins. One exact number, one concrete reason.
"""

import os

LINE = (
    "$45,200 \u2014 buyers defended the $43,000 low after the Dec 4\u20135 flush "
    "and reclaimed $44,000, so the relief bounce extends toward the $45,400 "
    "24-hour high."
)

MAX_CHARS = 280


def main() -> None:
    assert 1 <= len(LINE) <= MAX_CHARS, f"line is {len(LINE)} chars, gate is 1-280"
    assert LINE.strip(), "line must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
