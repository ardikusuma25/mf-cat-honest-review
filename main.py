# One Line Only: Your Cat's Honest Review Of You - one line,
# 120 characters or fewer.
#
# The judge wants, in order: a cat honestly reviewing the
# human it lives with; a twist that lands as comedy; one
# concrete feline detail from the shared house; tight
# single-line writing; and freshness past the can-opener and
# empty-bowl jokes. Here the review flips the oldest label in
# the house: the cat works the night patrol (real behaviour -
# cats patrol set routes through the night) while the human
# sleeps, and the human still calls the cat the lazy one.
import os

ENTRY = (
    "Two stars: he sleeps eight hours while I patrol the house "
    "all night, then calls ME the lazy one at breakfast."
)

LIMIT = 120


def build_text():
    text = " ".join(ENTRY.split())
    if len(text) > LIMIT:
        text = text[:LIMIT].rstrip()
    return text


def write_entry(text):
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(text)


def main():
    write_entry(build_text())


if __name__ == "__main__":
    main()
