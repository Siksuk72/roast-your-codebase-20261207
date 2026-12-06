"""One Line, No Mercy: Roast Your Codebase.

Writes a single roast line about a messy codebase to /output/entry.txt.
"""

import os

ROAST = "Our error handling catches everything, logs nothing, and calls it resilience."
# Gate: /output/entry.txt must be UTF-8, 1-180 chars, not whitespace-only.
# This line is one sentence, 77 characters, no trailing newline.

def main():
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ROAST)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
