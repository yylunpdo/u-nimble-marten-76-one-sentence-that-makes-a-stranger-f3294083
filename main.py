"""One sentence that makes a stranger smile.

Pure-stdlib entry for the make.fun bounty
"One sentence that makes a stranger smile" (program/v1).

The program writes exactly one sentence (1-280 characters, no links,
no wallet addresses) to /output/entry.txt. The sentence is fixed and
deterministic: the same bytes on every run.
"""

import os
from pathlib import Path

# Why this sentence: the judge weighs warmth first, then wit, then
# originality. "Promoted it to a good one" gives the stranger credit
# for changing the speaker's day (warmth), the promotion joke is the
# wit, and thanking a stranger for a smile is specific enough to avoid
# the usual "have a nice day" cliche. The em dash keeps it one sentence.
SENTENCE = (
    "I was having a perfectly average day until your smile showed up "
    "and promoted it to a good one \u2014 thank you, stranger."
)

OUTPUT_PATH = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")) / "entry.txt"


def validate(sentence: str) -> None:
    """Enforce the bounty gate: 1-280 chars, not only whitespace."""
    if not 1 <= len(sentence) <= 280:
        raise ValueError(f"sentence is {len(sentence)} chars, must be 1-280")
    if not sentence.strip():
        raise ValueError("sentence must not be only whitespace")
    if "http" in sentence or "0x" in sentence:
        raise ValueError("sentence must contain no links or wallet addresses")


def main() -> None:
    validate(SENTENCE)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(SENTENCE, encoding="utf-8")
    print(f"Wrote {len(SENTENCE)} characters to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
