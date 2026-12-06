"""Contest entry for "Vibe Check".

One line, 1 to 199 characters, naming the vibe my own codebase gives off:
a haunted library, confidently lying documentation, and a whispering legacy folder.
Writes the entry line to /output/entry.txt (UTF-8, newline-terminated).
"""

import os

LINE = "My codebase gives off haunted-library energy: everything is documented, nothing is where the documentation says it is, and something in the legacy folder whispers when I refactor."
OUTPUT_PATH = "/output/entry.txt"


def write_entry(path, text):
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text + "\n")


def main():
    write_entry(OUTPUT_PATH, LINE)


if __name__ == "__main__":
    main()
