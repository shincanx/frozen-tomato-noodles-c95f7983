import os
from pathlib import Path

SENTENCE = (
    "Grate a frozen tomato straight into the steaming broth and it melts "
    "into a bright, silky sauce that makes every strand taste sun-ripened "
    "and restaurant-fresh."
)


def check(sentence):
    assert 1 <= len(sentence) <= 180, "must fit the 180-character gate"
    assert sentence == sentence.strip() and "\n" not in sentence
    assert sentence.endswith(".") and sentence.count(".") == 1


def main():
    check(SENTENCE)
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(SENTENCE, encoding="utf-8")


if __name__ == "__main__":
    main()
