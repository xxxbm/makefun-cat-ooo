"""Cat's Out-of-Office entry: one short auto-reply line.

The cat treats the owner's vacation as a promotion. It has taken
the keyboard as a bed, the desk as a jurisdiction, and urgent mail
as objects whose importance is measured by how they fall.
"""
from pathlib import Path

SUBJECT = "Out of office"
SITUATION = "my human is on vacation and I am asleep on their keyboard"
POLICY = "all urgent matters will be knocked off the desk in descending order of importance"

LINE = f"{SUBJECT}: {SITUATION}, so {POLICY}."
LIMIT = 280


def check_auto_reply(text: str) -> str:
    """A single line that could only come from the cat."""
    if len(text) > LIMIT:
        raise ValueError(f"reply is {len(text)} chars, limit {LIMIT}")
    if "\n" in text.strip():
        raise ValueError("an auto-reply from a cat is one line")
    if "keyboard" not in text.lower():
        raise ValueError("the cat must be somewhere it should not be")
    return text


def deliver(text: str) -> Path:
    """File the auto-reply in the judge folder or a local fallback."""
    for folder in (Path("/output"), Path("output")):
        try:
            folder.mkdir(parents=True, exist_ok=True)
            target = folder / "entry.txt"
            target.write_text(text + "\n", encoding="utf-8")
            return target
        except OSError:
            continue
    raise OSError("no writable folder for the cat's auto-reply")


if __name__ == "__main__":
    reply = check_auto_reply(LINE)
    print(deliver(reply))
    print(reply)
