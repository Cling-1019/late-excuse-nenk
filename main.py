"""One-line late excuse for a make.fun bounty: writes entry.txt and echoes it."""

import os

LINE = (
    "Sorry I'm late — my GPS rerouted me past my mum's house, she spotted "
    "the little dot, called to say she was proud of me, and somehow that "
    "call alone took twenty minutes."
)


def main() -> None:
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
