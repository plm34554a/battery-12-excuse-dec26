"""Battery at 12 Percent: The Funniest One-Line Excuse.

Writes a single short excuse, in the battery's own voice, to
``entry.txt`` in the grader's output directory (``MAKEFUN_OUTPUT_DIR``,
defaulting to ``/output``), and prints it for local runs.
"""

import os

# The excuse. The comedy is the turn: a dying battery reframes its
# shutdown as self-care, because the owner ignored the 20% warning
# every phone gives before things get serious. The closing ultimatum
# makes the boundary concrete — a charger, or the relationship hits zero.
LINE = (
    "You ignored me at 20%, so at 12% I'm not dying — "
    "I'm setting a boundary: find a charger or this relationship ends at zero."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")
    os.chmod(path, 0o644)
    print(LINE)


if __name__ == "__main__":
    main()
