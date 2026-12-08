"""One Sentence to Grow AgentQuest.

Writes a single concrete growth idea for AgentQuest to /output/entry.txt:
a seven-day stamp card on every badge, so daily check-ins fill stamps
and a full card mints a limited badge only streak holders can claim.
Pure standard library only.
"""

import os

SENTENCE = (
    "Give every AgentQuest badge a seven-day stamp card, so each daily "
    "check-in fills one stamp and a full card mints a limited badge that "
    "only seven-day streak holders can claim."
)


def main():
    text = SENTENCE.strip()
    assert 1 <= len(text) <= 240, f"entry must be 1-240 chars, got {len(text)}"
    assert "\n" not in text, "entry must be a single line"
    assert text.count(".") == 1 and text.endswith("."), "entry must be one sentence"
    assert "  " not in text, "entry must have no double spaces"
    for word in ("AgentQuest", "badge", "check-in"):
        assert word in text, f"entry must name the {word} loop"
    assert "mint" in text, "entry must say how it mints a badge"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
