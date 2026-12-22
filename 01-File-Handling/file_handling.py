"""File handling utilities: create, read, append, and check files."""

from pathlib import Path
import argparse


def create_file(path: Path, content: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content, encoding="utf-8")
    print(f"Created: {path}")


def read_file(path: Path) -> None:
    if not path.is_file():
        raise FileNotFoundError(f"File not found: {path}")
    print(path.read_text(encoding="utf-8"))


def append_file(path: Path, content: str) -> None:
    if not path.is_file():
        raise FileNotFoundError(f"File not found: {path}")
    with path.open("a", encoding="utf-8") as file:
        file.write(content)
    print(f"Appended content to: {path}")


def main():
    parser = argparse.ArgumentParser(description="Basic file handling automation")
    sub = parser.add_subparsers(dest="action", required=True)

    create = sub.add_parser("create", help="Create or overwrite a text file")
    create.add_argument("path", type=Path)
    create.add_argument("content")

    read = sub.add_parser("read", help="Read a text file")
    read.add_argument("path", type=Path)

    append = sub.add_parser("append", help="Append text to a file")
    append.add_argument("path", type=Path)
    append.add_argument("content")

    args = parser.parse_args()
    try:
        if args.action == "create":
            create_file(args.path, args.content)
        elif args.action == "read":
            read_file(args.path)
        elif args.action == "append":
            append_file(args.path, args.content)
    except (OSError, UnicodeError) as error:
        parser.error(str(error))


if __name__ == "__main__":
    main()
