import os

EXCUSE = (
    "It works on my machine because Rudi, our night dispatcher, "
    "pointed 14 warehouse scanners at my laptop at 2 a.m., and now "
    "closing the lid deadlocks shipments, so I can never reboot or go home."
)


def main():
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(EXCUSE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
