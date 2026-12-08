from pathlib import Path

SENTENCE = (
    "Before claiming a fix, reproduce the failure, add a regression test that "
    "fails before and passes after the change, run the relevant suite, and "
    "report exact results plus unverified paths."
)


def main() -> None:
    if not SENTENCE.strip() or not (1 <= len(SENTENCE) <= 200):
        raise ValueError(f"Invalid sentence length: {len(SENTENCE)}")
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(SENTENCE, encoding="utf-8")


if __name__ == "__main__":
    main()
