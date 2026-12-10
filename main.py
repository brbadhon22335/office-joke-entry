"""Write the one-sentence office joke to /output/entry.txt."""

import os

LINE = "Our printer only jams when the CEO walks by, so facilities installed a cardboard CEO to take the hit."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
