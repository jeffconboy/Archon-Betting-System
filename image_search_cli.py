#!/usr/bin/env python3
"""
Image Search CLI

Command-line interface for image search and storage operations.

Usage:
    python image_search_cli.py search "Cal Raleigh" --max-results 20
    python image_search_cli.py batch "Cal Raleigh,Julio Rodriguez" --concurrent 5
    python image_search_cli.py batch-file roster.txt --concurrent 5
    python image_search_cli.py get "Cal Raleigh" --limit 10
    python image_search_cli.py stats "Cal Raleigh"
"""

import asyncio
import sys
import argparse
from pathlib import Path

# Add python/src to path
sys.path.insert(0, str(Path(__file__).parent / "python" / "src"))

from tools.image_search_manager import ImageSearchManager


async def search_command(args):
    """Search and save a single subject."""
    manager = ImageSearchManager()

    print(f"🔍 Searching for: {args.subject}")
    print(f"   Query: {args.query or f'{args.subject} baseball'}")
    print(f"   Max results: {args.max_results}\n")

    try:
        result = await manager.search_and_save(
            subject=args.subject,
            query=args.query or f"{args.subject} baseball",
            max_results=args.max_results
        )

        print(f"✅ Success!")
        print(f"   Search ID: {result['search_id']}")
        print(f"   URLs found: {result['url_count']}")

    except Exception as e:
        print(f"❌ Error: {e}")
        sys.exit(1)


async def batch_command(args):
    """Search and save multiple subjects from comma-separated list."""
    manager = ImageSearchManager()

    subjects = [s.strip() for s in args.subjects.split(",")]

    print(f"🔍 Batch searching {len(subjects)} subjects")
    print(f"   Max concurrent: {args.concurrent}")
    print(f"   Max results per subject: {args.max_results}\n")

    queries = [
        {
            "subject": subject,
            "query": f"{subject} baseball"
        }
        for subject in subjects
    ]

    try:
        results = await manager.search_and_save_batch(
            queries=queries,
            max_results=args.max_results,
            max_concurrent=args.concurrent
        )

        successful = [r for r in results if "search_id" in r]
        failed = [r for r in results if "error" in r]

        print(f"\n✅ Batch complete!")
        print(f"   Successful: {len(successful)}")
        print(f"   Failed: {len(failed)}")
        print(f"   Total URLs: {sum(r.get('url_count', 0) for r in successful)}\n")

        if successful:
            print("Successful searches:")
            for r in successful:
                print(f"   ✓ {r['subject']}: {r['url_count']} URLs")

        if failed:
            print("\nFailed searches:")
            for r in failed:
                print(f"   ✗ {r['subject']}: {r.get('error', 'Unknown error')}")

    except Exception as e:
        print(f"❌ Error: {e}")
        sys.exit(1)


async def batch_file_command(args):
    """Search and save multiple subjects from file (one per line)."""
    file_path = Path(args.file)

    if not file_path.exists():
        print(f"❌ File not found: {args.file}")
        sys.exit(1)

    with open(file_path) as f:
        subjects = [line.strip() for line in f if line.strip()]

    print(f"📄 Loaded {len(subjects)} subjects from {args.file}")

    # Convert to batch command args
    args.subjects = ",".join(subjects)
    await batch_command(args)


async def get_command(args):
    """Retrieve URLs for a subject."""
    manager = ImageSearchManager()

    print(f"📥 Retrieving URLs for: {args.subject}")
    if args.limit:
        print(f"   Limit: {args.limit}\n")

    try:
        urls = await manager.get_urls(args.subject, limit=args.limit)

        if not urls:
            print(f"❌ No URLs found for {args.subject}")
            print("   (Subject may not exist or has no searches)")
            sys.exit(1)

        print(f"✅ Found {len(urls)} URLs:\n")
        for i, url in enumerate(urls, 1):
            print(f"{i}. {url}")

    except Exception as e:
        print(f"❌ Error: {e}")
        sys.exit(1)


async def stats_command(args):
    """Get statistics for a subject."""
    manager = ImageSearchManager()

    print(f"📊 Statistics for: {args.subject}\n")

    try:
        stats = await manager.get_stats(args.subject)

        print(f"Total searches: {stats.get('total_searches', 0)}")
        print(f"Unique URLs: {stats.get('unique_urls', 0)}")

        last_search = stats.get('last_search_at')
        if last_search:
            print(f"Last search: {last_search}")
        else:
            print("Last search: Never")

    except Exception as e:
        print(f"❌ Error: {e}")
        sys.exit(1)


def main():
    """Main CLI entry point."""
    parser = argparse.ArgumentParser(
        description="Image Search CLI - Search and store high-resolution image URLs"
    )

    subparsers = parser.add_subparsers(dest="command", help="Command to execute")

    # Search command
    search_parser = subparsers.add_parser("search", help="Search and save a single subject")
    search_parser.add_argument("subject", help="Subject name (e.g., 'Cal Raleigh')")
    search_parser.add_argument("--query", help="Custom search query (default: '{subject} baseball')")
    search_parser.add_argument("--max-results", type=int, default=20, help="Max URLs to find (default: 20)")

    # Batch command
    batch_parser = subparsers.add_parser("batch", help="Search multiple subjects (comma-separated)")
    batch_parser.add_argument("subjects", help="Comma-separated subject names")
    batch_parser.add_argument("--concurrent", type=int, default=5, help="Max concurrent searches (default: 5)")
    batch_parser.add_argument("--max-results", type=int, default=20, help="Max URLs per subject (default: 20)")

    # Batch file command
    batch_file_parser = subparsers.add_parser("batch-file", help="Search subjects from file (one per line)")
    batch_file_parser.add_argument("file", help="Path to file with subject names")
    batch_file_parser.add_argument("--concurrent", type=int, default=5, help="Max concurrent searches (default: 5)")
    batch_file_parser.add_argument("--max-results", type=int, default=20, help="Max URLs per subject (default: 20)")

    # Get command
    get_parser = subparsers.add_parser("get", help="Get stored URLs for a subject")
    get_parser.add_argument("subject", help="Subject name")
    get_parser.add_argument("--limit", type=int, help="Limit number of URLs returned")

    # Stats command
    stats_parser = subparsers.add_parser("stats", help="Get statistics for a subject")
    stats_parser.add_argument("subject", help="Subject name")

    args = parser.parse_args()

    if not args.command:
        parser.print_help()
        sys.exit(1)

    # Execute command
    if args.command == "search":
        asyncio.run(search_command(args))
    elif args.command == "batch":
        asyncio.run(batch_command(args))
    elif args.command == "batch-file":
        asyncio.run(batch_file_command(args))
    elif args.command == "get":
        asyncio.run(get_command(args))
    elif args.command == "stats":
        asyncio.run(stats_command(args))


if __name__ == "__main__":
    main()
