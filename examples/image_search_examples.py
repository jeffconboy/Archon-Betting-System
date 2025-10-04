"""
Image Search Examples

Comprehensive examples of using the Image Search Storage System.
"""

import asyncio
import sys
from pathlib import Path

# Add python/src to path
sys.path.insert(0, str(Path(__file__).parent.parent / "python" / "src"))

from tools.image_search_manager import ImageSearchManager


async def example_1_single_search():
    """Example 1: Search and save a single player."""
    print("=" * 60)
    print("Example 1: Single Player Search")
    print("=" * 60)

    manager = ImageSearchManager()

    result = await manager.search_and_save(
        subject="Cal Raleigh",
        query="Cal Raleigh baseball",
        max_results=20
    )

    print(f"✓ Search completed")
    print(f"  Search ID: {result['search_id']}")
    print(f"  URLs found: {result['url_count']}")

    # Retrieve the URLs
    urls = await manager.get_urls("Cal Raleigh", limit=5)

    print(f"\n✓ Retrieved {len(urls)} URLs:")
    for i, url in enumerate(urls, 1):
        print(f"  {i}. {url[:80]}...")


async def example_2_bulk_search():
    """Example 2: Search multiple players in parallel."""
    print("\n" + "=" * 60)
    print("Example 2: Bulk Parallel Search")
    print("=" * 60)

    manager = ImageSearchManager()

    # Define multiple players
    mariners_players = [
        "Cal Raleigh",
        "Julio Rodriguez",
        "Logan Gilbert",
        "Luis Castillo",
        "George Kirby"
    ]

    queries = [
        {"subject": player, "query": f"{player} baseball"}
        for player in mariners_players
    ]

    print(f"Searching for {len(queries)} players...")

    results = await manager.search_and_save_batch(
        queries=queries,
        max_results=15,
        max_concurrent=3  # 3 at a time
    )

    print("\n✓ Bulk search completed:")
    total_urls = 0
    for result in results:
        if "search_id" in result:
            print(f"  ✓ {result['subject']}: {result['url_count']} URLs")
            total_urls += result['url_count']
        else:
            print(f"  ✗ {result['subject']}: Failed - {result.get('error')}")

    print(f"\nTotal URLs collected: {total_urls}")


async def example_3_retrieve_batch():
    """Example 3: Retrieve URLs for multiple players."""
    print("\n" + "=" * 60)
    print("Example 3: Batch Retrieval")
    print("=" * 60)

    manager = ImageSearchManager()

    subjects = ["Cal Raleigh", "Julio Rodriguez", "Logan Gilbert"]

    print(f"Retrieving URLs for {len(subjects)} players...")

    all_urls = await manager.get_urls_batch(subjects)

    print("\n✓ Retrieved URLs:")
    for subject, urls in all_urls.items():
        print(f"\n{subject}: {len(urls)} URLs")
        for url in urls[:2]:  # Show first 2
            print(f"  - {url[:70]}...")


async def example_4_custom_metadata():
    """Example 4: Add custom metadata to subjects."""
    print("\n" + "=" * 60)
    print("Example 4: Custom Metadata")
    print("=" * 60)

    manager = ImageSearchManager()

    result = await manager.search_and_save(
        subject="Cal Raleigh",
        query="Cal Raleigh catcher",
        max_results=10,
        subject_metadata={
            "team": "Seattle Mariners",
            "position": "Catcher",
            "number": 29,
            "debut_year": 2021
        },
        category="player"
    )

    print(f"✓ Saved with metadata")
    print(f"  Search ID: {result['search_id']}")
    print(f"  Custom metadata: team, position, number, debut_year")


async def example_5_search_stats():
    """Example 5: Get search statistics."""
    print("\n" + "=" * 60)
    print("Example 5: Search Statistics")
    print("=" * 60)

    manager = ImageSearchManager()

    subjects = ["Cal Raleigh", "Julio Rodriguez"]

    for subject in subjects:
        stats = await manager.get_stats(subject)

        print(f"\n{subject}:")
        print(f"  Total searches: {stats.get('total_searches', 0)}")
        print(f"  Unique URLs: {stats.get('unique_urls', 0)}")

        last_search = stats.get('last_search_at')
        if last_search:
            print(f"  Last search: {last_search}")
        else:
            print(f"  Last search: Never")


async def example_6_all_urls_for_subject():
    """Example 6: Get all URLs ever found for a subject."""
    print("\n" + "=" * 60)
    print("Example 6: All URLs (Across All Searches)")
    print("=" * 60)

    manager = ImageSearchManager()

    all_urls = await manager.get_all_urls("Cal Raleigh", limit=10)

    print(f"\n✓ Found {len(all_urls)} unique URLs across all searches:")
    for i, url_info in enumerate(all_urls, 1):
        print(f"\n{i}. {url_info['url'][:70]}...")
        print(f"   Domain: {url_info.get('source_domain', 'unknown')}")
        print(f"   First discovered: {url_info.get('discovered_at', 'unknown')}")


async def example_7_error_handling():
    """Example 7: Proper error handling."""
    print("\n" + "=" * 60)
    print("Example 7: Error Handling")
    print("=" * 60)

    manager = ImageSearchManager()

    # Try to search with potentially problematic query
    try:
        result = await manager.search_and_save(
            subject="NonExistentPlayer12345",
            query="NonExistentPlayer12345 baseball",
            max_results=20
        )

        print(f"✓ Search completed: {result['url_count']} URLs")

    except Exception as e:
        print(f"✗ Search failed: {e}")
        print(f"  This is expected - error handling working correctly")


async def example_8_from_file():
    """Example 8: Process subjects from a file."""
    print("\n" + "=" * 60)
    print("Example 8: Process from File")
    print("=" * 60)

    # Create example file
    example_file = Path("example_roster.txt")
    with open(example_file, "w") as f:
        f.write("Cal Raleigh\n")
        f.write("Julio Rodriguez\n")
        f.write("Logan Gilbert\n")

    print(f"✓ Created {example_file}")

    # Read file
    with open(example_file) as f:
        subjects = [line.strip() for line in f if line.strip()]

    print(f"✓ Loaded {len(subjects)} subjects")

    # Search
    manager = ImageSearchManager()
    queries = [{"subject": s, "query": f"{s} baseball"} for s in subjects]

    results = await manager.search_and_save_batch(
        queries=queries,
        max_results=10,
        max_concurrent=2
    )

    print(f"\n✓ Processed {len(results)} subjects")

    # Cleanup
    example_file.unlink()
    print(f"✓ Cleaned up {example_file}")


async def main():
    """Run all examples."""
    print("\n" + "🔍 IMAGE SEARCH EXAMPLES ".center(60, "="))
    print()

    try:
        await example_1_single_search()
        await example_2_bulk_search()
        await example_3_retrieve_batch()
        await example_4_custom_metadata()
        await example_5_search_stats()
        await example_6_all_urls_for_subject()
        await example_7_error_handling()
        await example_8_from_file()

        print("\n" + "=" * 60)
        print("✅ All examples completed successfully!")
        print("=" * 60)

    except Exception as e:
        print(f"\n❌ Example failed: {e}")
        raise


if __name__ == "__main__":
    asyncio.run(main())
