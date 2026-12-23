"""Create a timestamped inventory log of files in a directory."""

from pathlib import Path
from datetime import datetime
import argparse


def scan_directory(directory: Path, log_directory: Path) -> Path:
    if not directory.exists() or not directory.is_dir():
        raise NotADirectoryError(f"Not a valid directory: {directory}")

    log_directory.mkdir(parents=True, exist_ok=True)
    timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
    log_path = log_directory / f"directory_scan_{timestamp}.log"

    total_files = 0
    total_bytes = 0

    with log_path.open("w", encoding="utf-8") as log:
        log.write("DIRECTORY SCAN REPORT\n")
        log.write(f"Scanned directory: {directory.resolve()}\n")
        log.write(f"Created: {datetime.now().isoformat(timespec='seconds')}\n")
        log.write("=" * 72 + "\n")

        for path in sorted(directory.rglob("*")):
            if path.is_file():
                try:
                    size = path.stat().st_size
                    log.write(f"{path} | {size} bytes\n")
                    total_files += 1
                    total_bytes += size
                except OSError as error:
                    log.write(f"{path} | ERROR: {error}\n")

        log.write("=" * 72 + "\n")
        log.write(f"Total files: {total_files}\n")
        log.write(f"Total size: {total_bytes} bytes\n")

    return log_path


def main():
    parser = argparse.ArgumentParser(description="Scan a directory and write a log")
    parser.add_argument("directory", type=Path, help="Directory to scan")
    parser.add_argument("--logs", type=Path, default=Path("logs"),
                        help="Folder for report files (default: logs)")
    args = parser.parse_args()

    try:
        result = scan_directory(args.directory, args.logs)
        print(f"Scan completed. Report saved to: {result}")
    except (OSError, NotADirectoryError) as error:
        parser.error(str(error))


if __name__ == "__main__":
    main()
