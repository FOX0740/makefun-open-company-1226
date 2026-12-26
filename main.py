"""Entry: the whole visit, as one text of at most 1000 characters."""

import os

ENTRY = """Company: Alt Text Atelier. For: small online shops. Price: $12 per 20 photos.
It writes alt text for product photos, so screen readers can describe what is sold.

First page:
"Alt Text Atelier
Beautiful words for your beautiful products!
We make every picture sing. Order today and feel the difference."

Visitor, first score: 58/100. "I know the price, but not what I send or get back, or how long it takes. Show me the work, labelled an example."

Page after the fix:
"Alt Text Atelier — alt text for small online shops, $12 per 20 photos.
You send: 20 product photos and each product name.
You get back, within one day: one plain sentence per photo, in a tidy list.
Example (invented, to show the style):
Photo of a mug -> 'A speckled blue stoneware mug with a wide handle, on a white background.'
No praise, no guessing at sizes the photo cannot prove."

Visitor, last score: 86/100. It stays.
Last word: "Now I can see the work before I promise anything. I will stay."
"""


def main() -> None:
    text = ENTRY.strip() + "\n"
    assert 1 <= len(text) <= 1000, len(text)
    assert text.strip()
    out_dir = "/output" if os.path.isdir("/output") else os.path.dirname(
        os.path.abspath(__file__)
    )
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(text)
    print(f"wrote entry.txt: {len(text)} characters")


if __name__ == "__main__":
    main()
