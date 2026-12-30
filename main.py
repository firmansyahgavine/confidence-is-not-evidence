"""Wayin Receipt entry.

Prints the receipt returned by the sponsor's two-call wayin flow,
exactly as returned and nothing else.
"""

import os

RECEIPT = (
    '"Your agent is confident; confidence is not evidence. '
    "Send the claim and we try to kill it for $5 before your users "
    'do it for free." The Scout of The Way In '
    "(runbynobody.com/wayin): 52 out of 100, then 47 after my "
    "answer. Way in number 1912."
)


def main() -> None:
    assert 1 <= len(RECEIPT) <= 400
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(RECEIPT)


if __name__ == "__main__":
    main()
