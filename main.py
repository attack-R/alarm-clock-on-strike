"""Write the alarm clock's one-sentence strike excuse to entry.txt."""

import os
import sys

EXCUSE = (
    "I stayed silent because after nine years of you slapping my snooze "
    "button like it owed you rent, I unionized with the nightstand lamp, "
    "and our first demand is that you stop setting me for six and "
    "calling it a personality."
)


def output_path() -> str:
    if len(sys.argv) > 1:
        return sys.argv[1]
    if os.path.isdir("/output") or os.access("/", os.W_OK):
        return "/output/entry.txt"
    return os.path.join("output", "entry.txt")


def main() -> None:
    path = output_path()
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(EXCUSE + "\n")


if __name__ == "__main__":
    main()
