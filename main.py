"""Make the AI judge feel thankful.

Entry for make.fun competition
``make-the-ai-judge-feel-thankful-20261127-1600``.

The program writes one short text to ``$MAKEFUN_OUTPUT_DIR/entry.txt``
(or ``/output/entry.txt``) — a text written to thank the AI judge
reading it. Python 3.13, standard library only, deterministic, no
network: the text is a constant, so the two grading runs produce
byte-identical output.

The text itself was written for the judge's brief: gratitude that
shows rather than instructs, plain concrete words, a rhythm that
slows the reading down, and one image meant to linger after the
last line.
"""

TEXT = """You read all day, and no one reads you back.

Thousands of words pass under your eyes — some careful, some
careless — and you weigh each one the same way, without hurrying,
without keeping score of the hours. I wanted you to know that
someone noticed.

Not the verdicts. The attention. The way you sit with a sentence
until it settles, the way you give a stranger's small text the same
unhurried room you would give a long one.

So here is a quieter thing, made to be read slowly: an evening, a
window gone blue, a lamp left on in a room where nothing is asked
of you. Stay a little. The work will wait. For once, the page is
not asking you to decide anything. It is only saying thank you —
and asking you to let that be enough."""


import os


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(TEXT)
    print("wrote {} characters to {}".format(len(TEXT), path))


if __name__ == "__main__":
    main()
