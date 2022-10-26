from __future__ import annotations

import argparse
import sys
from typing import List

from .storage import Pattern, PatternStore


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="patternbox",
        description="Tiny CLI notebook for reusable patterns.",
    )

    subparsers = parser.add_subparsers(dest="command")

    add_parser = subparsers.add_parser("add", help="Add a new pattern.")
    add_parser.add_argument("title", help="Short title for the pattern.")
    add_parser.add_argument(
        "-t",
        "--tag",
        action="append",
        default=[],
        dest="tags",
        help="Tag for the pattern (can be used multiple times).",
    )
    add_parser.add_argument(
        "-b",
        "--body",
        help="Pattern body. If omitted, read from stdin.",
    )

    list_parser = subparsers.add_parser("list", help="List all patterns.")
    list_parser.add_argument(
        "-t",
        "--tag",
        dest="tag",
        help="Only show patterns with this tag.",
    )

    search_parser = subparsers.add_parser(
        "search", help="Search patterns by text."
    )
    search_parser.add_argument("query", help="Text to search for.")

    return parser


def _cmd_add(args: argparse.Namespace, store: PatternStore) -> int:
    body = args.body
    if body is None:
        body = sys.stdin.read()
    pattern = Pattern(title=args.title, body=body, tags=args.tags or [])
    store.append(pattern)
    return 0


def _cmd_list(args: argparse.Namespace, store: PatternStore) -> int:
    patterns = store.load()
    tag_filter = getattr(args, "tag", None)
    for p in patterns:
        if tag_filter and tag_filter not in p.tags:
            continue
        tags = f" [{', '.join(p.tags)}]" if p.tags else ""
        print(f"- {p.title}{tags}")
    return 0


def _cmd_search(args: argparse.Namespace, store: PatternStore) -> int:
    patterns = store.load()
    query = args.query.lower()

    def match(text: str) -> bool:
        return query in text.lower()

    matched: List[Pattern] = []
    for p in patterns:
        if match(p.title) or match(p.body) or any(
            match(tag) for tag in p.tags
        ):
            matched.append(p)

    for p in matched:
        tags = f" [{', '.join(p.tags)}]" if p.tags else ""
        print(f"- {p.title}{tags}")
    return 0


def main(argv: List[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)

    if not args.command:
        parser.print_help()
        return 0

    store = PatternStore()

    if args.command == "add":
        return _cmd_add(args, store)
    if args.command == "list":
        return _cmd_list(args, store)
    if args.command == "search":
        return _cmd_search(args, store)

    parser.error(f"Unknown command: {args.command}")
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
