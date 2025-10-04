# Image Search Storage System

Automated system for searching Google Images, extracting high-resolution URLs, and storing them in a Supabase database with parallel processing support.

## Features

✅ **High-Resolution URLs** - Extracts original source URLs (not Google thumbnails)
✅ **Parallel Processing** - Search 50+ subjects concurrently
✅ **Deduplication** - URLs stored once, referenced many times
✅ **Batch Operations** - Optimized bulk inserts
✅ **Search History** - Track all searches over time
✅ **CLI + API** - Command-line tool and Python API
✅ **Scalable** - Handles thousands of subjects × thousands of URLs

## Quick Start

### 1. Setup Database

Create a fresh Supabase project (separate from Archon):

1. Go to [supabase.com](https://supabase.com) and create new project
2. Run the schema SQL:
   ```bash
   # Copy SQL from database/image_search_schema.sql
   # Paste into Supabase SQL Editor and run
   ```

### 2. Configure Environment

```bash
# Copy example config
cp .env.images.example .env.images

# Edit .env.images with your credentials
IMAGE_SEARCH_SUPABASE_URL=https://your-project.supabase.co
IMAGE_SEARCH_SUPABASE_KEY=your-service-role-key
```

### 3. Install Dependencies

```bash
pip install supabase python-dotenv
# crawl4ai already installed from previous work
```

## Usage

### CLI Tool

#### Single Player Search

```bash
python image_search_cli.py search "Cal Raleigh" --max-results 20
```

Output:
```
🔍 Searching for: Cal Raleigh
   Query: Cal Raleigh baseball
   Max results: 20

✅ Success!
   Search ID: uuid-123
   URLs found: 18
```

#### Bulk Search (Comma-Separated)

```bash
python image_search_cli.py batch "Cal Raleigh,Julio Rodriguez,Logan Gilbert" --concurrent 5
```

#### Bulk Search (From File)

```bash
# Create roster.txt
echo "Cal Raleigh" > mariners_roster.txt
echo "Julio Rodriguez" >> mariners_roster.txt
echo "Logan Gilbert" >> mariners_roster.txt

# Run batch
python image_search_cli.py batch-file mariners_roster.txt --concurrent 5
```

Output:
```
📄 Loaded 3 subjects from mariners_roster.txt
🔍 Batch searching 3 subjects
   Max concurrent: 5
   Max results per subject: 20

✅ Batch complete!
   Successful: 3
   Failed: 0
   Total URLs: 54

Successful searches:
   ✓ Cal Raleigh: 18 URLs
   ✓ Julio Rodriguez: 20 URLs
   ✓ Logan Gilbert: 16 URLs
```

#### Retrieve URLs

```bash
python image_search_cli.py get "Cal Raleigh" --limit 10
```

Output:
```
📥 Retrieving URLs for: Cal Raleigh
   Limit: 10

✅ Found 10 URLs:

1. https://mlb.com/cal-raleigh-image1.jpg
2. https://reuters.com/cal-raleigh-action.jpg
3. https://nytimes.com/athletics/cal-raleigh.jpg
...
```

#### Get Statistics

```bash
python image_search_cli.py stats "Cal Raleigh"
```

Output:
```
📊 Statistics for: Cal Raleigh

Total searches: 3
Unique URLs: 45
Last search: 2025-10-03T12:00:00Z
```

### Python API

#### Single Search

```python
import asyncio
from python.src.tools.image_search_manager import ImageSearchManager

async def main():
    manager = ImageSearchManager()

    # Search and save
    result = await manager.search_and_save(
        subject="Cal Raleigh",
        query="Cal Raleigh baseball",
        max_results=20
    )

    print(f"Search ID: {result['search_id']}")
    print(f"URLs found: {result['url_count']}")

    # Retrieve later
    urls = await manager.get_urls("Cal Raleigh", limit=10)
    for url in urls:
        print(url)

asyncio.run(main())
```

#### Bulk/Parallel Search

```python
import asyncio
from python.src.tools.image_search_manager import ImageSearchManager

async def main():
    manager = ImageSearchManager()

    # Define subjects
    queries = [
        {"subject": "Cal Raleigh", "query": "Cal Raleigh baseball"},
        {"subject": "Julio Rodriguez", "query": "Julio Rodriguez baseball"},
        {"subject": "Logan Gilbert", "query": "Logan Gilbert baseball"},
        # ... up to 100+ subjects
    ]

    # Search in parallel (5 at a time)
    results = await manager.search_and_save_batch(
        queries=queries,
        max_results=20,
        max_concurrent=5
    )

    # Check results
    for result in results:
        if "search_id" in result:
            print(f"✓ {result['subject']}: {result['url_count']} URLs")
        else:
            print(f"✗ {result['subject']}: {result.get('error')}")

asyncio.run(main())
```

#### Retrieve URLs for Multiple Subjects

```python
async def get_team_images():
    manager = ImageSearchManager()

    subjects = ["Cal Raleigh", "Julio Rodriguez", "Logan Gilbert"]

    # Get URLs for all subjects
    all_urls = await manager.get_urls_batch(subjects)

    for subject, urls in all_urls.items():
        print(f"{subject}: {len(urls)} URLs")
        for url in urls[:3]:  # Show first 3
            print(f"  - {url}")

asyncio.run(get_team_images())
```

## Architecture

```
┌──────────────────────────────┐
│   ImageSearchManager         │
│   (Integration Layer)        │
└──────────────────────────────┘
          │
    ┌─────┴─────┐
    ▼           ▼
┌─────────┐  ┌──────────────────────┐
│ Searcher│  │ StorageService       │
│         │  │                      │
│crawl4ai │  │ - Batch operations   │
│Google   │  │ - Deduplication      │
│Images   │  │ - Subject tracking   │
└─────────┘  └──────────────────────┘
                      │
                      ▼
            ┌──────────────────┐
            │  Supabase DB     │
            │                  │
            │ - image_subjects │
            │ - image_searches │
            │ - image_urls     │
            │ - search_results │
            └──────────────────┘
```

## Database Schema

### Tables

**image_subjects** - Normalized subjects (players, teams)
- `id` (uuid)
- `name` (text, unique)
- `category` (text)
- `metadata` (jsonb)

**image_searches** - Search operations
- `id` (uuid)
- `subject_id` (uuid → image_subjects)
- `query` (text)
- `actual_results` (int)

**image_urls** - Deduplicated URLs
- `id` (uuid)
- `url` (text)
- `url_hash` (text, unique)
- `source_domain` (text)

**search_results** - Junction table
- `search_id` (uuid → image_searches)
- `url_id` (uuid → image_urls)
- `position` (int)

## Performance

### Benchmarks

**Single search:**
- ~10 seconds per player

**Bulk search (50 players):**
- Sequential: ~8 minutes
- Parallel (5 concurrent): ~2 minutes
- **Speedup: 4x**

**Database operations:**
- 1,000 URLs inserted in ~1 second (batched)
- Deduplication adds <100ms overhead

### Optimization Tips

1. **Use batch operations** for 10+ subjects
2. **Adjust concurrency** based on your connection (default: 5)
3. **Increase max_results** sparingly (more = slower)
4. **Monitor rate limits** - Google may throttle excessive requests

## Troubleshooting

### No URLs Found

```
❌ Found 0 image URLs
```

**Causes:**
- Google rate limiting
- Query too specific
- Network issues

**Solutions:**
- Wait 5-10 minutes between large batches
- Use broader query (e.g., just name without "baseball")
- Check internet connection

### Database Connection Error

```
❌ Error: Invalid configuration: IMAGE_SEARCH_SUPABASE_URL not set
```

**Solution:**
- Verify `.env.images` exists
- Check URL and key are correct
- Ensure Supabase project is active

### Import Errors

```
ModuleNotFoundError: No module named 'supabase'
```

**Solution:**
```bash
pip install supabase python-dotenv
```

## Advanced Features

### Custom Metadata

```python
result = await manager.search_and_save(
    subject="Cal Raleigh",
    query="Cal Raleigh baseball",
    max_results=20,
    subject_metadata={
        "team": "Seattle Mariners",
        "position": "Catcher",
        "number": 29
    }
)
```

### Filter by Domain

```python
# Get all URLs for a subject
all_urls = await manager.get_all_urls("Cal Raleigh")

# Filter by domain
mlb_urls = [u for u in all_urls if "mlb.com" in u["source_domain"]]
reuters_urls = [u for u in all_urls if "reuters.com" in u["source_domain"]]
```

### Search History

```python
stats = await manager.get_stats("Cal Raleigh")

print(f"Total searches: {stats['total_searches']}")
print(f"Unique URLs collected: {stats['unique_urls']}")
print(f"Last search: {stats['last_search_at']}")
```

## Examples Directory

See `examples/image_search_examples.py` for more code examples:
- Basic search and retrieval
- Bulk team roster processing
- Custom metadata tagging
- Error handling patterns
- Progress tracking

## Files

```
Archon/
├── .env.images                  # Your credentials (DO NOT COMMIT)
├── .env.images.example          # Template
├── image_search_cli.py          # CLI tool
├── IMAGE_SEARCH_README.md       # This file
├── database/
│   └── image_search_schema.sql  # Database schema
├── examples/
│   └── image_search_examples.py # Code examples
└── python/src/tools/
    ├── image_search_v2.py              # URL searcher
    ├── image_search_config.py          # Configuration
    ├── image_search_storage_service.py # Database layer
    └── image_search_manager.py         # High-level API
```

## License

Part of the Archon project.
