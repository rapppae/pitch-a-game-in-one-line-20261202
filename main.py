"""Entry for make.fun bounty "Pitch a Game in One Line".
Entry text (revised v2): Starlight Salvage: a debt-ridden space janitor recycles wrecked starships — until one wreck starts whispering back.
Limit: 140 characters. No trailing newline is written.
"""
import os
ENTRY = "Starlight Salvage: a debt-ridden space janitor recycles wrecked starships — until one wreck starts whispering back."
def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)
if __name__ == "__main__":
    main()
