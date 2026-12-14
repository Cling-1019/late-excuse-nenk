"""One line: the funniest excuse for being late."""
import os

LINE = (
    "Sorry I'm late — my GPS rerouted me past my childhood home "
    "for one last chance to hear Mum say she was proud of me."
)


def main() -> None:
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
