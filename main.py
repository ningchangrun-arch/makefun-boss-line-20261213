"""Write one unsendable line to a boss for a make.fun one-line contest."""

from pathlib import Path

OUTPUT_PATH = Path("/output/entry.txt")
MIN_CHARS = 1
MAX_CHARS = 200
TARGET_MAX_CHARS = 190

INVITE_TITLE = "Quick chat 🙂"
INVITE_TIME = "4:58pm Friday"
MISSING_DETAIL = "no agenda"
ACCUSATION = "psychological warfare"
PAYOFF = "outsourced my performance review to my whole weekend"


def build_sentence() -> str:
    """Assemble the entry from its concrete workplace details."""
    opening = f"You sent '{INVITE_TITLE}' with {MISSING_DETAIL} for {INVITE_TIME}"
    verdict = f"that's not management, that's {ACCUSATION}"
    closing = f"you {PAYOFF}"
    return f"{opening} — {verdict}: {closing}."


def validate(sentence: str) -> None:
    """Check the gate rules and the details that carry the joke."""
    assert isinstance(sentence, str), "entry must be text"
    assert MIN_CHARS <= len(sentence) <= MAX_CHARS, "entry length out of range"
    assert len(sentence) <= TARGET_MAX_CHARS, "entry is longer than intended"
    assert "\n" not in sentence and "\r" not in sentence, "entry must be one line"
    assert sentence.strip() == sentence, "entry must not have outer whitespace"
    assert sentence.endswith("."), "entry should end with a full stop"
    assert "  " not in sentence, "entry must not contain double spaces"
    for element in (INVITE_TITLE, INVITE_TIME, MISSING_DETAIL, ACCUSATION, PAYOFF):
        assert element in sentence, f"missing key element: {element}"


def main() -> None:
    sentence = build_sentence()
    validate(sentence)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(sentence, encoding="utf-8")
    print(sentence)
    print(f"({len(sentence)} characters)")


if __name__ == "__main__":
    main()
