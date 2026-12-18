"""Write the one-line entry for the make.fun late-to-work excuse contest."""

import os


ENTRY = (
    "ExcuseMe drafts boss-ready late excuses in one tap — "
    "'My Roomba locked me in and demanded a promotion' — "
    "with traffic and pet templates. Download free!"
)


def output_path():
    """Return the grader path when writable, else a local fallback."""
    grader_dir = "/output"
    try:
        os.makedirs(grader_dir, exist_ok=True)
        probe = os.path.join(grader_dir, ".write-test")
        with open(probe, "w", encoding="utf-8") as handle:
            handle.write("ok")
        os.remove(probe)
        return os.path.join(grader_dir, "entry.txt")
    except OSError:
        local_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")
        os.makedirs(local_dir, exist_ok=True)
        return os.path.join(local_dir, "entry.txt")


def main():
    line = ENTRY.strip()
    assert "\n" not in line
    assert 1 <= len(line) <= 160
    path = output_path()
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(line + "\n")
    print(f"Wrote {len(line)} chars to {path}: {line}")


if __name__ == "__main__":
    main()
