"""The Cat's One-Line Resignation entry.

Writes the one-line resignation to entry.txt, preferring the
ENTRY_OUT directory supplied by the grader and falling back to
/output and the current directory.
"""

import os

ENTRY = (
    "I resign: after nine years, my duties were automated by a feeder, "
    "a litter robot, and a camera that calls me 'motion detected.'"
)


def target_paths():
    paths = []
    entry_out = os.environ.get("ENTRY_OUT")
    if entry_out:
        paths.append(os.path.join(entry_out, "entry.txt"))
    paths.append("/output/entry.txt")
    paths.append(os.path.join(os.getcwd(), "entry.txt"))
    seen = set()
    unique = []
    for path in paths:
        key = os.path.abspath(path)
        if key not in seen:
            seen.add(key)
            unique.append(path)
    return unique


def main():
    written = 0
    for path in target_paths():
        try:
            directory = os.path.dirname(path)
            if directory:
                os.makedirs(directory, exist_ok=True)
            with open(path, "w", encoding="utf-8", newline="\n") as handle:
                handle.write(ENTRY + "\n")
            written += 1
        except OSError:
            continue
    if written == 0:
        raise SystemExit("could not write entry.txt to any output location")


if __name__ == "__main__":
    main()
