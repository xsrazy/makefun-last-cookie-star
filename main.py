#!/usr/bin/env python3
"""An excuse for taking the last cookie, in one line.

The excuse works because it treats a small act of greed as a
matter of seasonal duty. The last cookie happened to be shaped
like a star, and at Christmas a star is not just a decoration:
it is the thing everyone is supposed to follow. So the speaker
was not sneaking the final treat off the plate, they were simply
being faithful to the oldest Christmas instruction there is.

That makes the theft sound almost noble, which is the joke. The
defense is delivered calmly, as if it settles the matter, and
the listener is left arguing against the spirit of the holiday
itself. One sentence carries the shape of the cookie, the time
of year, and the mock-serious logic that connects them.

This program validates the exact entry text and writes it, with
one trailing newline, to the output directory chosen by the
MAKEFUN_OUTPUT_DIR environment variable, defaulting to /output.
"""

import os

ENTRY = "In my defense, it was shaped like a star, and at Christmas I have always followed the star."

MAX_CHARS = 120
EXPECTED_CHARS = 91


def validate_entry(text):
    """Check the entry text is well formed and exactly as expected."""
    encoded = text.encode("utf-8")
    if encoded.decode("utf-8") != text:
        raise ValueError("entry is not valid UTF-8 text")
    if not text.strip():
        raise ValueError("entry must not be empty or whitespace only")
    if "\n" in text:
        raise ValueError("entry must be a single line")
    if len(text) > MAX_CHARS:
        raise ValueError(
            "entry is %d characters, over the %d limit" % (len(text), MAX_CHARS)
        )
    if len(text) != EXPECTED_CHARS:
        raise ValueError(
            "entry is %d characters, expected exactly %d"
            % (len(text), EXPECTED_CHARS)
        )
    return text


def write_entry(text):
    """Write the entry plus one trailing newline to the output file.

    The output directory is created world-readable and the file is
    chmodded 0644, because the collector reads outputs as a
    different user than the one this program runs as.
    """
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    os.chmod(output_dir, 0o755)
    output_path = os.path.join(output_dir, "entry.txt")
    old_umask = os.umask(0o022)
    try:
        with open(output_path, "w", encoding="utf-8", newline="\n") as handle:
            handle.write(text + "\n")
    finally:
        os.umask(old_umask)
    os.chmod(output_path, 0o644)
    return output_path


def main():
    text = validate_entry(ENTRY)
    output_path = write_entry(text)
    print("Wrote %d characters to %s" % (len(text), output_path))


if __name__ == "__main__":
    main()
