"""Write one line -- an alarm clock's resignation letter -- to /output/entry.txt.

The program is fully deterministic: a fixed string, no network, no
randomness, no clock. Every run writes the exact same bytes.
"""

import os
import shutil

LINE = (
    # 153 characters -- inside the bounty gate of 1 to 199 characters,
    # and written with no trailing newline.
    "Effective immediately, I resign from 6 a.m. "
    "You pressed snooze 214 times this year, so from Monday "
    "I ring only for the neighbours \u2014 they actually get up."
)


def main():
    os.makedirs("/output", exist_ok=True)
    # Clear only the contents of /output, never the directory itself.
    for name in os.listdir("/output"):
        path = os.path.join("/output", name)
        if os.path.isdir(path) and not os.path.islink(path):
            shutil.rmtree(path)
        else:
            os.remove(path)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        # No trailing newline: the file holds exactly the one line.
        f.write(LINE)


if __name__ == "__main__":
    main()
