"""make.fun entry: Your Bus Drove Right Past Your Stop - One-Sentence Excuse.

The bus itself explains, in exactly one sentence, why it sailed past
the stop while the rider stood there waving. Written fresh for this
bounty; no input files, no network, no secrets.
"""

import os

SENTENCE = (
    "I saw you waving, but my wing mirror was too busy admiring itself "
    "to warn me, so by the time I looked up your stop was already waving "
    "goodbye from my rear window."
)


def main() -> None:
    # The gate accepts UTF-8 text of 1-280 characters, exactly one sentence.
    text = SENTENCE.strip()
    if not 1 <= len(text) <= 280:
        raise SystemExit(f"entry is {len(text)} characters, outside the 1-280 gate")
    if text.count(".") != 1 or not text.endswith("."):
        raise SystemExit("entry must be exactly one sentence")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
