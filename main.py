"""A one-line out-of-office auto-reply: Grandma has taken over the inbox.
She already has opinions about the boss, and she is not shy about sharing them.
"""

import os

OPENER = "I'm away until Thursday"
SITUATION = "Grandma answers my emails now"
PUNCH = "She already told my boss to eat something and call his mother"

ENTRY = f"{OPENER} — {SITUATION}. {PUNCH}."


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)
    print(f"Characters: {len(ENTRY)}")


if __name__ == "__main__":
    main()
