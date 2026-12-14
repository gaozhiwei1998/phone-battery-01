"""Entry for make.fun: What Your Phone Battery Really Thinks of You.

Writes the verdict to /output/entry.txt (gate: 200, 25 words max).

Why this line: at three percent the battery has earned the right
to judge, and the charges are precise — a sunset video, a message
to the ex, and a mass app update, the three worst uses of a dying
phone. It is a verdict, not a complaint: the battery is listing
evidence. Twenty words, inside both the character gate and the
word limit, with the question mark doing the sentencing.
"""
import os

LINE = "Three percent left, and you choose now to film a sunset, message your ex, and update every app you own?"
# Gates from the rules: entry.txt 1-200 characters, 25 words max.
GATE = 200


def write_entry(line, out_dir):
    """Check gate and word count, then write entry.txt."""
    text = line.strip()
    if not text:
        raise ValueError("line is empty")
    if len(text) > GATE:
        raise ValueError("line is over the 200-character gate")
    if len(text.split()) > 25:
        raise ValueError("line is over the 25-word limit")
    os.makedirs(out_dir, exist_ok=True)
    destination = os.path.join(out_dir, "entry.txt")
    with open(destination, "w", encoding="utf-8") as out:
        out.write(text)
    return destination


def main():
    write_entry(LINE, os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))


if __name__ == "__main__":
    main()
