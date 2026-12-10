"""Agents vs Humans: One Sentence on Who Ships Better Apps.

The program writes one entry text to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output/entry.txt) and prints it to stdout.
"""

import os

# The thesis: by the end of 2027 AI agents ship better everyday apps,
# because they grind through edge cases before lunch and never punt
# a fix to the next sprint, the way human teams do.
SENTENCE = "By the end of 2027, AI agents will ship better everyday apps than humans, because they test a thousand edge cases before lunch and never say 'we'll fix it in the next sprint'."

OUTPUT_NAME = "entry.txt"


def entry_path() -> str:
    """Return the path the harness reads the entry text from."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    return os.path.join(out_dir, OUTPUT_NAME)


def main() -> None:
    path = entry_path()
    with open(path, "w", encoding="utf-8") as f:
        f.write(SENTENCE)
    print(SENTENCE)


if __name__ == "__main__":
    main()
