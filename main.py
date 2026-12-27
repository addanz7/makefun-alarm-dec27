"""Print the alarm clock's excuse and save it for grading."""

import os


def main():
    entry_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")
    with open(entry_path, encoding="utf-8") as handle:
        text = handle.read().strip()

    if not text or "\n" in text or len(text) > 160:
        raise ValueError("entry must be one non-empty line of at most 160 characters")

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if output_dir:
        os.makedirs(output_dir, exist_ok=True)
        output_path = os.path.join(output_dir, "entry.txt")
        with open(output_path, "w", encoding="utf-8") as handle:
            handle.write(text + "\n")

    print(text)


if __name__ == "__main__":
    main()
