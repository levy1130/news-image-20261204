"""Write the Dec 4, 2026 world-news summary image to /output/entry.png.

The image is stored in the repository as entry.jpg; this program copies it
to the output path. It makes no network calls and writes the same bytes on
every run.
"""
import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))


def main():
    src = os.path.join(HERE, "entry.jpg")
    os.makedirs("/output", exist_ok=True)
    shutil.copyfile(src, "/output/entry.png")
    print("wrote /output/entry.png (%d bytes)" % os.path.getsize(src))


if __name__ == "__main__":
    main()
