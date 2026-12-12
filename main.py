import os

ENTRY = "it works on my machine because the password reset link boomerangs to localhost, so at 7:04 locked-out Priya clicked it and landed on her own laptop"


def main():
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
