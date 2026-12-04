"""A dead-straight pitch: the comb sells hope, not hair care."""

import os
from pathlib import Path

PRICE_USD = 9
LINE = (
    f"Sir, this ${PRICE_USD} comb isn't for hair you have — "
    "it's for the confidence of a man who still checks the mirror "
    "like the hair might come back."
)


def main() -> None:
    if not 1 <= len(LINE) <= 199 or "$9" not in LINE or "\n" in LINE:
        raise ValueError("pitch must be one line of at most 199 characters and name its price")
    destination = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    destination.mkdir(parents=True, exist_ok=True)
    (destination / "entry.txt").write_text(LINE, encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
