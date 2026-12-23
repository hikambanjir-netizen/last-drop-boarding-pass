"""Your Phone at 3%: one original funny sentence, spoken by the phone.

The grader runs this program and reads /output/entry.txt. The gate wants
UTF-8 text of 1 to 140 characters; the judge wants one English sentence
from a phone whose battery has just hit 3%.
"""

import os

LINE = (
    "Please stop shaking me like a ketchup bottle; "
    "at 3%, the last thing coming out is your boarding pass."
)


def write_entry(directory: str) -> None:
    os.makedirs(directory, exist_ok=True)
    path = os.path.join(directory, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE)


def main() -> None:
    # One sentence, inside the 140-character gate, checked before writing.
    assert 1 <= len(LINE) <= 140
    assert LINE.count(".") == 1 and LINE.endswith(".")
    try:
        write_entry("/output")
    except OSError:
        # Local runs without a writable /output still produce the entry.
        write_entry("output")


if __name__ == "__main__":
    main()
