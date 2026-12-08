"""Write the deterministic One-Line Memecoin Pitch entry."""

import os


ENTRY = "Crumbargo: make pigeons negotiate."


def validate(output_path: str) -> None:
    with open(output_path, "rb") as entry_file:
        entry_bytes = entry_file.read()
    entry = entry_bytes.decode("utf-8")
    assert len(entry.splitlines()) == 1
    assert 1 <= len(entry) <= 160
    assert not entry_bytes.endswith(b"\n")
    assert b"\r" not in entry_bytes
    assert entry == entry.strip()
    assert entry.endswith(".") and entry[:-1].find(".") == -1
    assert entry == ENTRY


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "wb") as entry_file:
        entry_file.write(ENTRY.encode("utf-8"))
    validate(output_path)


if __name__ == "__main__":
    main()
