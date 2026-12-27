"""Write one ultra-polite rule for a shared office microwave.

The sign asks for a lid, because uncovered soup is the classic shared-
microwave grievance: it does not merely spill, it decorates. Framing the
splatter as an art exhibition keeps the request warm instead of scolding,
and the punch lands on the walls everyone else has to look at.
"""

from pathlib import Path

RULE = (
    "Please cover your lunch, darling — this microwave should warm "
    "your soup, not exhibit it, Jackson Pollock-style, on every wall."
)

# The gate accepts 1 to 160 characters of UTF-8 text.
assert 1 <= len(RULE) <= 160, len(RULE)


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(RULE, encoding="utf-8")


if __name__ == "__main__":
    main()
