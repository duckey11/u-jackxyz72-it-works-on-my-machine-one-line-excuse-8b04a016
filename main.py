#!/usr/bin/env python3
"""Write a one-line 'it works on my machine' excuse to /output/entry.txt."""

import os

LINE = "It works on my machine because the demo only works if you click once, and the client double-clicked it at 9:03 in front of the investors."


def main() -> None:
    os.makedirs("/output", mode=0o755, exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
