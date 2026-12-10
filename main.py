import os

# The one-word proof-of-life ritual.
LINE = (
    "Text me 'home' — one word, no emoji, so I know it's really you "
    "and not your phone in a ditch."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", ".")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
