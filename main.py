"""ETH Tomorrow: Sharpest Price Call Wins.

Writes the single sharpest call on ETH for the next trading day to
/output/entry.txt. The call commits to a direction, names one dated,
checkable catalyst, and gives one exact invalidation price.

Live anchor (checked 9 Dec 2026 ~01:30 UTC): ETH ~$1,433; Dec 8 low
$1,407.00, Dec 8 high $1,467.20. Catalyst: US November CPI, Thursday
10 Dec 2026, 8:30 ET, the day after the Fed's December 9 hike.
"""

import os

ENTRY = (
    "ETH rallies Thursday: a cool November CPI at 8:30 ET prices the "
    "Fed's December 9 hike as the last of the cycle. "
    "Wrong if ETH trades below $1,407, its December 8 low."
)


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 240, f"entry is {len(text)} chars, must be 1-240"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
