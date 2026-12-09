"""Out-of-office one-liner: a dad who just learned to text is answering
the author's emails first, and the punchline is his verdict on the
reader's email — it can wait its turn."""

import os

OPENER = "I'm away until Thursday — "
SITUATION = "my dad learned to text and is answering my emails first"
PUNCH = "He says yours can wait its turn."


def build_entry() -> str:
    return f"{OPENER}{SITUATION}. {PUNCH}"


def main() -> None:
    line = build_entry()
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(line)
    print(line)
    print(f"characters: {len(line)}")


if __name__ == "__main__":
    main()
