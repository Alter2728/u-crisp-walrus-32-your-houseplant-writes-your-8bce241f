"""Write the entry text: a performance review filed by a houseplant.

The plant scores its owner in flat appraisal language -- watering
inconsistent, light placement poor, communication limited to "oh
no" -- then delivers the verdict: no bonus, and the bathroom fern
has been promoted over you. Specific care detail, earnest plant
voice, hardest beat last. 171 characters, under the 200-character
gate. Selected as top of five candidates by the local judge filter
(76/100) and a swap-order duel against the runner-up, winning both
orders.
"""

import os

LINE = (
    'Performance review: watering inconsistent, light placement poor, '
    'communication limited to "oh no" — no bonus recommended, and the '
    "bathroom fern has been promoted over you."
)


def main() -> None:
    # Gate: UTF-8, one line, 1-200 characters, not only whitespace.
    # Verified locally (grade-local's scorer is sealed for this
    # bounty): writes exactly the 171-character / 173-byte line to
    # /output/entry.txt, and re-running it is byte-identical.
    assert LINE.strip() and 1 <= len(LINE) <= 200 and "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
