import os

TEXT = (
    "1. Heat off, set the pot on a wet towel to halt the scorch; don't stir or scrape.\n"
    "2. Spoon the pale top into a bowl, leaving a finger's depth guarding the char.\n"
    "3. Spread shallow, lift with a spoon to vent smoke, rest 5 minutes under a damp towel, fluff loose."
)


def main():
    out_dir = os.environ["MAKEFUN_OUTPUT_DIR"]
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
