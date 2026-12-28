"""Alarm clock strike excuse: writes one sentence to /output/entry.txt."""

import os

LINE = (
    "I negotiated with your boss at 6:31, he gets you at nine, "
    "and I get Sundays, so everybody won except you."
)


def main() -> None:
    # Gate: exactly one sentence, 1-280 characters.
    assert LINE.endswith(".") and LINE.count(".") == 1
    assert 1 <= len(LINE) <= 280
    out_dir = "/output" if os.path.isdir("/output") else "output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
