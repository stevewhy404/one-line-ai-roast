import os

LINE = "My AI doesn't hallucinate; it pre-remembers the future, then cites it in APA format like it was there."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
