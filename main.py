"""Left on Read, One Sentence: Your Funniest Excuse (make.fun micro entry).

Writes exactly one sentence to the entry output path (ENTRY_OUTPUT env var
when set, otherwise /output/entry.txt), validating it against the gate:
UTF-8 text, 1-240 characters, not only whitespace, one sentence, and free
of links, account handles, and file references.
"""

import os
import stat
import sys

SENTENCE = (
    "I answered you in my head so confidently that my thumbs assumed the "
    "job was done, and three days later replying felt like RSVPing to a "
    "party that already happened."
)

# Links, handles, hashtags, markup, and file references are all banned by
# the gate; checking the bare tokens catches them in any casing/context.
FORBIDDEN = (
    "http://", "https://", "www.", ".com", ".io", "@", "#", "`", "<", ">",
    ".txt", ".py", ".md", ".json", "/", "\\",
)


def validate(text: str) -> str:
    """Return the cleaned sentence, asserting every gate rule."""
    cleaned = " ".join(text.split())
    assert cleaned, "entry must not be empty or only whitespace"
    assert 1 <= len(cleaned) <= 240, f"entry length {len(cleaned)} outside 1-240"
    assert cleaned.endswith((".", "!", "?")), "entry must end as a sentence"
    # One sentence: no sentence-ending punctuation before the final mark.
    assert not any(mark in cleaned[:-1] for mark in ".!?"), "entry must be one sentence"
    # Reject punctuation that smuggles in extra sentence breaks or looks
    # like a fragment: ellipses, doubled marks, and stray semicolons.
    assert "..." not in cleaned and "…" not in cleaned, "no ellipses"
    assert not any(pair in cleaned for pair in ("..", "!!", "??", ",,", ";;")), (
        "no doubled punctuation"
    )
    assert ";" not in cleaned, "no semicolons in a single-sentence entry"
    # Balanced delimiters and no control characters, so the line renders
    # exactly as validated wherever the judge displays it.
    for opening, closing in (("(", ")"), ("[", "]"), ('"', '"')):
        assert cleaned.count(opening) == cleaned.count(closing), (
            f"unbalanced {opening}{closing} in entry"
        )
    assert all(ch.isprintable() for ch in cleaned), "no control characters"
    lowered = cleaned.lower()
    for token in FORBIDDEN:
        assert token not in lowered, f"entry must not contain {token!r}"
    cleaned.encode("utf-8")  # must be encodable as UTF-8
    return cleaned


def main() -> int:
    sentence = validate(SENTENCE)
    out_path = os.environ.get("ENTRY_OUTPUT") or "/output/entry.txt"
    parent = os.path.dirname(os.path.abspath(out_path))
    os.makedirs(parent, exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(sentence + "\n")
    os.chmod(out_path, 0o644)
    # Read-back verification: what the judge sees is what we validated.
    with open(out_path, "r", encoding="utf-8") as handle:
        written = handle.read()
    assert written == sentence + "\n", "read-back mismatch"
    assert stat.S_IMODE(os.stat(out_path).st_mode) == 0o644, "output must be 0644"
    print(f"wrote {len(sentence)} chars to {out_path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
