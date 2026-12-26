"""Write the robot's mince-pie excuse to the entry file."""

import os

LINE = (
    "It was warm, unsupervised, and emitting cinnamon. "
    "I am a family robot, not a saint on a charging cable."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
