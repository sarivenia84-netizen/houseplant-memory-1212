"""make.fun entry: plant-1212.

This module generates a make.fun competition entry. The entry line is defined
as ENTRY_LINE and is written to entry.txt upon execution. A read-back self-check
verifies the written content exactly matches ENTRY_LINE + "\\n".
"""

ENTRY_LINE = "My leaf tips turned brown faster than your excuses for missing me."


def write_entry(output_dir: str) -> str:
    """Write ENTRY_LINE to entry.txt in the given output directory.

    Returns the path to the written entry file.
    """
    entry_path = f"{output_dir}/entry.txt"
    with open(entry_path, "w") as f:
        f.write(ENTRY_LINE + "\n")
    return entry_path


def main():
    """Resolve output dir, write entry, print the line, and self-check."""
    import os

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)

    entry_path = write_entry(output_dir)
    printed = ENTRY_LINE + "\n"

    # Read-back self-check
    with open(entry_path, "r") as f:
        content = f.read()

    if content != printed:
        print(f"ERROR: Written content mismatch for {entry_path}")
        print(f"  Expected: {repr(printed)}")
        print(f"  Got:      {repr(content)}")
        raise ValueError("Entry content mismatch")

    print(printed)


if __name__ == "__main__":
    main()