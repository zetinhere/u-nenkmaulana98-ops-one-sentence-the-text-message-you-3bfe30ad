"""Writes one sentence to /output/entry.txt: the text message I wish I had
sent and never did. Pure standard library, deterministic."""

import os

MESSAGE = (
    "hey, i got the job we used to talk about on your porch swing, and i "
    "just sat in my car for ten minutes after they told me because "
    "you're still the first person i wanted to call"
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(MESSAGE)


if __name__ == "__main__":
    main()
