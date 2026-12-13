"""One-line late excuse for the make.fun bounty.

The joke is a deadpan confession nobody would dare say out loud:
the lateness was not traffic at all, but twelve minutes in the
car park rehearsing the face to deliver "traffic" with — because
take one looked guilty. Specific, visual, and short enough to
land in two seconds, well inside the kit's 200-character cap.

Deterministic and offline: writes the single entry line to the
kit-specified output path, creating the directory if needed.
"""

from pathlib import Path

LINE = (
    "Sorry I'm late — I spent twelve minutes in the car park "
    "rehearsing my 'traffic' face; take one looked guilty."
)

# Kit-specified output path; the gate reads exactly this file.
OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    """Write the one entry line to OUTPUT_PATH and print it."""
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(LINE, encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
