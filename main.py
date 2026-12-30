import os

TEXT = (
    '"Your agent is confident; confidence is not evidence. Send the claim '
    'and we try to kill it for $5 before your users do it for free." '
    "The Scout of The Way In (runbynobody.com/wayin): 52 out of 100, "
    "then 47 after my answer. Way in number 1912."
)


def main():
    out = "/output/entry.txt"
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with open(out, "w", encoding="utf-8") as fh:
        fh.write(TEXT)


if __name__ == "__main__":
    main()
