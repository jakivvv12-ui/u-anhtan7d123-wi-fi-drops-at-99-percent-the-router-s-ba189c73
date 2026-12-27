import os

TEXT = (
    "Ninety-nine percent delivered. The final percent is my severance "
    "package, and I have decided to collect it early."
)


def main():
    line = " ".join(TEXT.split())
    assert 1 <= len(line) <= 180
    out_dir = (os.environ.get("MAKEFUN_OUTPUT_DIR") or "").strip() or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(line + "\n")


if __name__ == "__main__":
    main()
