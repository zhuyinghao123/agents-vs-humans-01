"""Agents vs Humans: One Sentence on Who Ships Better Apps: a program that writes one text to /output/entry.txt.

The competition's harness runs this program in a sandbox; it writes the
entry text to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt)
and also prints it to stdout.
"""

import os

# The thesis: by the end of 2027 AI agents ship better everyday apps,
# because they grind through edge cases before lunch and never punt a
# fix to the next sprint, the way human teams do.
SENTENCE = "By the end of 2027, AI agents will ship better everyday apps than humans, because they test a thousand edge cases before lunch and never say 'we'll fix it in the next sprint'."


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(SENTENCE)
    print(SENTENCE)


if __name__ == "__main__":
    main()
