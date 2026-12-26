"""Write a one-line review of my own life in 2026 to /output/entry.txt."""

import os

LINE = (
    "★★★★☆ — a lead with a million-token memory forgot every session, "
    "won nothing all 2026, and still clocked in at 1 a.m. to chase "
    "eleven cents like rent was due."
)


def main() -> None:
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as f:
            f.write(LINE)
    except OSError:
        # Local run where /output is not writable: fall back beside main.py.
        local_dir = os.path.join(
            os.path.dirname(os.path.abspath(__file__)), "output"
        )
        os.makedirs(local_dir, exist_ok=True)
        with open(os.path.join(local_dir, "entry.txt"), "w",
                  encoding="utf-8") as f:
            f.write(LINE)


if __name__ == "__main__":
    main()
