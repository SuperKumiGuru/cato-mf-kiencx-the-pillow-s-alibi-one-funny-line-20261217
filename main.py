#!/usr/bin/env python3
# One-Liner: A pillow defends its right to extra rebound recovery time after three hours' face-down crying damage.
"""The Pillow's Alibi — writes one funny pillow excuse to /output/entry.txt."""

import os

LINE = "You gave me permanent indentations crying face-down for three hours — don't expect me just springing back in the morning."

def main() -> None:
    output_dir = "/output"
    output_path = f"{output_dir}/entry.txt"
    os.makedirs(output_dir, exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
