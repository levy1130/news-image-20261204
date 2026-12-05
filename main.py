"""Write the Dec 4, 2026 world-news summary image to /output/entry.png.

The image is stored in the repository as base64 text (entry.jpg.b64) so the
entry stays plain text; this program decodes it and writes the image bytes.
It makes no network calls and writes the same bytes on every run.
"""
import base64
import os

HERE = os.path.dirname(os.path.abspath(__file__))


def main():
    with open(os.path.join(HERE, "entry.jpg.b64"), "r", encoding="ascii") as f:
        data = base64.b64decode("".join(f.read().split()))
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.png", "wb") as f:
        f.write(data)
    print("wrote /output/entry.png (%d bytes)" % len(data))


if __name__ == "__main__":
    main()
