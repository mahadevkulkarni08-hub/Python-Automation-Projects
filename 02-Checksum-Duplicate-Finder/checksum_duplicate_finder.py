"""Find duplicate files by comparing SHA-256 checksums."""

from pathlib import Path
import argparse
import hashlib


def calculate_checksum(file_path: Path) -> str:
    digest = hashlib.sha256()
    with file_path.open("rb") as file:
        for chunk in iter(lambda: file.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def find_duplicates(directory: Path) -> dict[str, list[Path]]:
    if not directory.exists() or not directory.is_dir():
        raise NotADirectoryError(f"Not a valid directory: {directory}")

    checksum_map: dict[str, list[Path]] = {}
    for path in directory.rglob("*"):
        if path.is_file():
            try:
                checksum = calculate_checksum(path)
                checksum_map.setdefault(checksum, []).append(path)
            except OSError as error:
                print(f"Skipped {path}: {error}")

    return {key: paths for key, paths in checksum_map.items() if len(paths) > 1}


def main():
    parser = argparse.ArgumentParser(description="Find duplicate files using SHA-256")
    parser.add_argument("directory", type=Path, help="Directory to scan")
    args = parser.parse_args()

    duplicates = find_duplicates(args.directory)
    if not duplicates:
        print("No duplicate files found.")
        return

    for checksum, paths in duplicates.items():
        print(f"\nSHA-256: {checksum}")
        for path in paths:
            print(f"  {path}")

    print(f"\nDuplicate groups found: {len(duplicates)}")


if __name__ == "__main__":
    main()
