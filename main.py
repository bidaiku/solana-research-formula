import os

ENTRY = 'Each morning: check Solana TPS and fees, the top three new programs by calls, one governance vote, and one wallet flow over $1M, then write what changed.'


def main() -> None:
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(ENTRY)
    except OSError:
        pass
    print(ENTRY)


if __name__ == "__main__":
    main()
