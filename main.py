"""Write a one-line product review of being human to /output/entry.txt."""

import os

REVIEW = (
    "Impressive thumbs, disappointing everything attached: hiccups in "
    "quiet meetings, sunburn from optimism, and feelings with no mute "
    "button: "
    "two stars, both thumbs."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    tmp_path = "/output/.entry.txt.tmp"
    with open(tmp_path, "w", encoding="utf-8") as fh:
        fh.write(REVIEW)
    os.replace(tmp_path, "/output/entry.txt")
    os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()
