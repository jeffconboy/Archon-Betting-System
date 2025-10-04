"""
Process all MLB players: search for images and store with mlb_id
"""
import asyncio
import asyncpg
from pathlib import Path
import sys
import os

sys.path.insert(0, str(Path(__file__).parent / "python" / "src"))

from tools.image_search_manager import ImageSearchManager
from tools.image_search_config import ImageSearchConfig

# MLB Database connection from environment
MLB_DB_URL = os.getenv("MLB_DATABASE_URL", "")


async def get_all_mlb_players():
    """Get all active MLB players from database"""
    conn = await asyncpg.connect(MLB_DB_URL)

    players = await conn.fetch('''
        SELECT player_id, mlb_id, mlb_name, current_team, position
        FROM players_orm
        WHERE active = true AND mlb_name IS NOT NULL
        ORDER BY mlb_name
    ''')

    await conn.close()
    return players


async def process_player(manager, player, semaphore):
    """Process a single player"""
    async with semaphore:
        mlb_id = player['mlb_id']
        name = player['mlb_name']
        team = player['current_team'] or 'No Team'

        try:
            print(f"  Processing: {name:30s} | MLB ID: {mlb_id:6d} | {team}")

            # Search and save with mlb_id
            # Search for 15 URLs, validation will filter to ~5 high-res
            result = await manager.search_and_save(
                subject=name,
                query=f"{name} baseball",
                max_results=15,
                mlb_id=mlb_id  # Add MLB ID
            )

            print(f"    ✓ {result['url_count']} high-res URLs (from {result['urls_searched']} searched)")
            return {'success': True, 'player': name, 'count': result['url_count']}

        except Exception as e:
            print(f"    ✗ Error: {str(e)[:80]}")
            return {'success': False, 'player': name, 'error': str(e)}


async def main():
    print("🏀 MLB Player Image Search Processor")
    print("=" * 60)

    # Validate config
    is_valid, error = ImageSearchConfig.validate()
    if not is_valid:
        print(f"❌ Configuration error: {error}")
        return

    if not MLB_DB_URL:
        print(f"❌ MLB_DATABASE_URL environment variable not set")
        print("   Set it in .env.images or export it in your shell")
        return

    print(f"✓ Image Search Database: {ImageSearchConfig.SUPABASE_URL}")
    print(f"✓ MLB Database: {MLB_DB_URL[:50]}...")
    print()

    # Get all players
    print("📥 Fetching MLB players...")
    players = await get_all_mlb_players()
    print(f"✓ Found {len(players)} active players\n")

    # Create manager
    manager = ImageSearchManager()

    # Process all players in parallel (5 concurrent, ~5 high-res images each)
    print(f"🔍 Processing players (5 concurrent, validating for 1200×800+ resolution)...")
    print("-" * 60)

    semaphore = asyncio.Semaphore(5)
    tasks = [process_player(manager, player, semaphore) for player in players]
    results = await asyncio.gather(*tasks)

    # Summary
    print()
    print("=" * 60)
    print("📊 SUMMARY")
    print("=" * 60)

    successful = [r for r in results if r['success']]
    failed = [r for r in results if not r['success']]

    total_urls = sum(r['count'] for r in successful)

    print(f"✅ Successful: {len(successful)}/{len(players)} players")
    print(f"🖼️  Total URLs: {total_urls:,}")
    print(f"📊 Average: {total_urls / len(successful):.1f} URLs per player" if successful else "")

    if failed:
        print(f"\n❌ Failed: {len(failed)} players")
        for f in failed[:5]:  # Show first 5 failures
            print(f"  - {f['player']}: {f['error'][:60]}")
        if len(failed) > 5:
            print(f"  ... and {len(failed) - 5} more")

    print("\n✅ Done!")


if __name__ == "__main__":
    asyncio.run(main())
