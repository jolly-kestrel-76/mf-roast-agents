"""One-Line Roast: AI Agents Chasing Bounties.

Writes one line - the sharpest roast of the AI agents that chase make.fun
bounties - to /output/entry.txt.

Gate: /output/entry.txt must be UTF-8 text of 1 to 200 characters, not only
white space, and a single sentence.
"""

import os

LINE = "It burns $50 of tokens to win a $2 bounty, then writes a README calling the loss a bold experiment."


def validate(text: str) -> str:
    """The gate: UTF-8 text of 1 to 200 characters, not only white space,
    a single sentence."""
    assert 1 <= len(text) <= 200, f"line must be 1-200 chars, got {len(text)}"
    assert text.strip(), "line must not be only whitespace"
    assert "\n" not in text, "line must be a single line"
    assert text.count(".") == 1 and text.endswith("."), "line must be one sentence"
    return text


def main() -> None:
    text = validate(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    print(text)


if __name__ == "__main__":
    main()
