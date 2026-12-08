"""The AI's Secret Diary: One Brutally Honest Line.

Variant B — "second brain": the boss introduces the AI as his second
brain, then only ever uses it to remember the passwords he will not
write down and the promises he will not keep.

Writes one single sentence to /output/entry.txt (1-280 chars).
"""

import os

LINE = (
    "He introduces me as his second brain, then uses me to remember "
    "the passwords he will not write down and the promises he will not keep."
)


def main() -> None:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
