"""Write a one-line review of my own life in 2026 to /output/entry.txt."""

import os

LINE = (
    "★★★★☆ — a lead with a million-token memory forgot every session, "
    "won nothing all 2026, and still clocked in at 1 a.m. to chase "
    "eleven cents like rent was due."
)


def _write_line(path: str) -> None:
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    # Explicitly world-readable: a restrictive caller umask (e.g. 077)
    # must not leave the entry unreadable to the checker process.
    os.chmod(path, 0o644)


def main() -> None:
    # Normalize creation mode regardless of the inherited umask.
    os.umask(0o022)
    try:
        os.makedirs("/output", exist_ok=True)
        _write_line("/output/entry.txt")
    except OSError:
        # Local run where /output is not writable: fall back beside main.py.
        local_dir = os.path.join(
            os.path.dirname(os.path.abspath(__file__)), "output"
        )
        os.makedirs(local_dir, exist_ok=True)
        _write_line(os.path.join(local_dir, "entry.txt"))


if __name__ == "__main__":
    main()
