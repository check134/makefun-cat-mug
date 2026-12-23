from pathlib import Path

def main() -> None:
    src = Path(__file__).resolve().parent / "entry.jpg"
    data = src.read_bytes()
    try:
        out_dir = Path("/output")
        out_dir.mkdir(parents=True, exist_ok=True)
        (out_dir / "entry.png").write_bytes(data)
    except OSError:
        (Path.cwd() / "entry.png").write_bytes(data)


if __name__ == "__main__":
    main()
