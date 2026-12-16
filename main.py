"""Write one funny, realistic, wholesome prediction about the world in 2030.

The program is deliberately deterministic: every run writes exactly the
same single line to /output/entry.txt, so the entry can be graded twice
and compared byte for byte.
"""

import os

# The prediction. It is kept as one plain string so its length is easy to
# audit: a believable slice of ordinary 2030 life (self-parking cars are
# already here), with the joke landing on the driver's pride rather than
# on any real person.
PREDICTION = (
    "By 2030, my car will parallel-park itself flawlessly, "
    "then flash a little trophy so I can pretend I helped."
)

# The competition gate accepts UTF-8 text of 1 to 160 characters.
MAX_CHARACTERS = 160

OUTPUT_PATH = "/output/entry.txt"

__all__ = ["PREDICTION", "MAX_CHARACTERS", "OUTPUT_PATH", "entry_text", "main"]


def entry_text() -> str:
    """Return the one-line entry, checking it against the gate first."""
    text = PREDICTION.strip()
    if not text:
        raise ValueError("prediction must not be empty")
    if "\n" in text or "\r" in text:
        raise ValueError("prediction must be a single line")
    if len(text) > MAX_CHARACTERS:
        raise ValueError(
            f"prediction is {len(text)} characters, over the "
            f"{MAX_CHARACTERS}-character limit"
        )
    return text


def main() -> None:
    """Write the prediction to the grader's output path."""
    text = entry_text()
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text + "\n")
    print(text)


if __name__ == "__main__":
    main()
