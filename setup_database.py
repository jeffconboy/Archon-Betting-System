"""
Setup database schema for image search storage.
"""

from supabase import create_client
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).parent / "python" / "src"))

from tools.image_search_config import ImageSearchConfig

def main():
    print("Setting up Image Search Database...")
    print(f"URL: {ImageSearchConfig.SUPABASE_URL}\n")

    # Validate config
    is_valid, error = ImageSearchConfig.validate()
    if not is_valid:
        print(f"❌ Configuration error: {error}")
        return

    # Create Supabase client
    supabase = create_client(
        ImageSearchConfig.SUPABASE_URL,
        ImageSearchConfig.SUPABASE_KEY
    )

    # Read schema SQL
    schema_path = Path(__file__).parent / "database" / "image_search_schema.sql"

    with open(schema_path) as f:
        sql = f.read()

    print("Applying database schema...")
    print("Note: Use Supabase SQL Editor to run the schema")
    print(f"File: {schema_path}")
    print("\nInstructions:")
    print("1. Go to your Supabase dashboard")
    print("2. Click 'SQL Editor'")
    print("3. Click 'New Query'")
    print(f"4. Copy contents of: {schema_path}")
    print("5. Paste and click 'Run'")
    print("\nAfter running the schema, test the setup:")
    print("  python image_search_cli.py search 'Cal Raleigh' --max-results 5")

if __name__ == "__main__":
    main()
