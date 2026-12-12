import os

ENTRY = (
    "Four stars: at 2:11am he held my lid shut with a cookbook for exactly "
    "three minutes — a man who keeps a promise that late is developing."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 199
    assert "\n" not in ENTRY
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")
    os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()
