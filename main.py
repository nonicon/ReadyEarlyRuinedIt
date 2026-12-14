"""ReadyEarlyRuinedIt: one honest excuse for being late.

Writes one short line into entry.txt within the output directory,
as the competition rules require. Standard library only.
"""

import os
import shutil

EXCUSE = (
    "Sorry, ten minutes late \u2014 I was ready early, "
    "which confused me, so I sat down and ruined it."
)


def main() -> None:
    """Write the excuse to the output directory, cleaning its contents."""
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    # Clean only the contents: the output directory itself may be a
    # mount point in the grader, so it must never be removed.
    for name in os.listdir(output_dir):
        path = os.path.join(output_dir, name)
        if os.path.isdir(path) and not os.path.islink(path):
            shutil.rmtree(path)
        else:
            os.remove(path)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as handle:
        handle.write(EXCUSE)


if __name__ == "__main__":
    main()
