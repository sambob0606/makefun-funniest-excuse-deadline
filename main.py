import os

ENTRY = "I didn't miss the deadline — my calendar hallucinated a second Tuesday and I filed the work there, with citations."


def main():
    assert 1 <= len(ENTRY) <= 240
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
