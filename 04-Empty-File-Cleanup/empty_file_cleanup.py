"""Find and optionally remove empty files. Dry-run is the default."""

from pathlib import Path
import argparse


def find_empty_files(directory: Path) -> list[Path]:
    if not directory.exists() or not directory.is_dir():
        raise NotADirectoryError(f"Not a valid directory: {directory}")

    empty_files = []
    for path in directory.rglob("*"):
        try:
            if path.is_file() and path.stat().st_size == 0:
                empty_files.append(path)
        except OSError as error:
            print(f"Could not inspect {path}: {error}")
    return empty_files


def main():
    parser = argparse.ArgumentParser(description="Find empty files safely")
    parser.add_argument("directory", type=Path, help="Directory to inspect")
    parser.add_argument("--delete", action="store_true",
                        help="Actually delete empty files (default is report-only)")
    args = parser.parse_args()

    try:
        empty_files = find_empty_files(args.directory)
    except (OSError, NotADirectoryError) as error:
        parser.error(str(error))

    if not empty_files:
        print("No empty files found.")
        return

    print("Empty files found:")
    for path in empty_files:
        print(f"  {path}")

    if not args.delete:
        print(f"\nDry run: {len(empty_files)} file(s) listed; nothing was deleted.")
        print("Run again with --delete to remove them.")
        return

    confirmation = input(f"Delete these {len(empty_files)} empty file(s)? Type DELETE: ")
    if confirmation != "DELETE":
        print("Cancelled. No files were deleted.")
        return

    deleted = 0
    for path in empty_files:
        try:
            path.unlink()
            deleted += 1
        except OSError as error:
            print(f"Could not delete {path}: {error}")

    print(f"Deleted {deleted} empty file(s).")


if __name__ == "__main__":
    main()
