"""Late excuse A: print it, then save it."""
import os

ENTRY = (
    "Sorry I am late, my alarm and I had a disagreement "
    "and it chose silence as its final answer."
)


def main():
    print(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/output.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
