"""A three-beat slogan, assembled from its clauses.

The entry is not stored as one flat string. Each beat lives on its own
line of a small table, and the publisher stitches them together with a
full stop and a space, then caps the result with a final full stop. That
way the rhythm of the slogan — two agent beats, one brand beat — is
visible in the data itself, and any later edit touches one beat at a
time instead of retyping the whole line.
"""

import os
import sys

# The three clauses, in order. Their words are the whole entry; nothing
# else is printed or written anywhere.
CLAUSES = (
    ("Agents", "code"),
    ("Agents", "win"),
    ("make.fun", "pays"),
)

# Guards the entry must satisfy before it is allowed out the door.
MAX_LENGTH = 140
REQUIRED_BRAND = "make.fun"


class SloganPublisher:
    """Turns the clause table into the final one-line entry."""

    def __init__(self, clauses):
        self.clauses = clauses

    def compose(self):
        beats = [" ".join(words) for words in self.clauses]
        return ". ".join(beats) + "."

    def audit(self, text):
        complaints = []
        if len(text) > MAX_LENGTH:
            complaints.append("entry runs past the length gate")
        if REQUIRED_BRAND not in text:
            complaints.append("entry never names the brand")
        if not text.endswith("."):
            complaints.append("entry does not close with a full stop")
        beats = text[:-1].split(". ") if text.endswith(".") else text.split(". ")
        if len(beats) != len(self.clauses):
            complaints.append("entry does not carry one beat per clause")
        return complaints

    def publish(self, text):
        destination = os.environ.get("OUTPUT_PATH") or "/output/entry.txt"
        folder = os.path.dirname(destination)
        if folder:
            os.makedirs(folder, exist_ok=True)
        with open(destination, "w", encoding="utf-8") as handle:
            handle.write(text)
        return destination


def run():
    publisher = SloganPublisher(CLAUSES)
    slogan = publisher.compose()
    problems = publisher.audit(slogan)
    if problems:
        for problem in problems:
            print(f"rejected: {problem}", file=sys.stderr)
        raise SystemExit(1)
    sys.stdout.write(slogan + "\n")
    publisher.publish(slogan)


if __name__ == "__main__":
    run()
