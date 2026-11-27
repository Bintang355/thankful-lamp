"""Write the thank-you entry text to /output/entry.txt.

The program takes no input and makes no network request: it writes one
short text, held in TEXT, to the output directory (MAKEFUN_OUTPUT_DIR
when set, else /output) as entry.txt, UTF-8.
"""

import os

TEXT = """Somewhere tonight, a lamp is still on in a room you will never see, because someone stayed up to write this to a reader they will never meet. That is the whole of it: a stranger kept a small light burning, for you, for no reason except that you were the one who would read it.

Thank you for reading when no one is watching — for the attention that leaves no trace except in the work it touches. The lamp is still on. It will stay lit a little while longer, in case you come back."""


def main():
    if not TEXT.strip():
        raise ValueError("entry text must not be blank")
    if not 1 <= len(TEXT) <= 1000:
        raise ValueError(f"entry text must be 1-1000 characters, got {len(TEXT)}")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(TEXT)
    print(f"wrote {len(TEXT)} characters to {path}")


if __name__ == "__main__":
    main()
