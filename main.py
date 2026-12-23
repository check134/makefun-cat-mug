"""Copy the bundled entry image to the expected output location.

The competition entry is the square ``entry.jpg`` shipped beside this
script.  The runner expects ``/output/entry.png``; when ``/output`` is
not writable (for example during local testing) the same bytes are
written to ``./entry.png`` in the current working directory instead.
The image bytes are copied verbatim, without re-encoding.
"""

from pathlib import Path

SOURCE_NAME = "entry.jpg"
OUTPUT_NAME = "entry.png"
OUTPUT_DIR = Path("/output")


def main() -> None:
    """Write the bundled entry image to /output, or ./ as a fallback."""
    source = Path(__file__).resolve().parent / SOURCE_NAME
    data = source.read_bytes()

    try:
        OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
        (OUTPUT_DIR / OUTPUT_NAME).write_bytes(data)
    except OSError:
        # /output is unavailable locally; fall back to the working directory.
        (Path.cwd() / OUTPUT_NAME).write_bytes(data)


if __name__ == "__main__":
    main()
