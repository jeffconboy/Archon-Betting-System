# Image Search Setup Guide

Quick setup guide to get the Image Search Storage System running.

## Prerequisites

- Python 3.12+
- Supabase account
- `crawl4ai` already installed

## Setup Steps

### 1. Create Supabase Project

1. Go to https://supabase.com
2. Create new project (NOT the Archon one)
3. Wait for project to initialize (~2 minutes)
4. Get credentials:
   - Click "Settings" → "API"
   - Copy "Project URL"
   - Copy "service_role" key (NOT anon key)

### 2. Run Database Schema

1. In Supabase dashboard, click "SQL Editor"
2. Click "New Query"
3. Copy contents of `database/image_search_schema.sql`
4. Paste into editor
5. Click "Run" (bottom right)
6. Verify: You should see "Success. No rows returned" message
7. Check tables created:
   - Go to "Table Editor"
   - You should see: `image_subjects`, `image_searches`, `image_urls`, `search_results`

### 3. Configure Environment

```bash
# Copy example
cp .env.images.example .env.images

# Edit .env.images
nano .env.images  # or use your editor

# Add your credentials:
IMAGE_SEARCH_SUPABASE_URL=https://YOUR-PROJECT.supabase.co
IMAGE_SEARCH_SUPABASE_KEY=your-service-role-key-here

# Save and close
```

### 4. Install Python Dependencies

```bash
pip install supabase python-dotenv
```

### 5. Test the Setup

```bash
# Test CLI
python image_search_cli.py search "Cal Raleigh" --max-results 5

# Expected output:
# 🔍 Searching for: Cal Raleigh
# ✅ Success!
#    URLs found: 5
```

## Verification Checklist

✅ Supabase project created
✅ Database schema applied (4 tables visible)
✅ `.env.images` file configured
✅ Dependencies installed
✅ Test search successful

## Troubleshooting

### Error: "Invalid configuration"

**Problem:** Environment variables not loaded

**Solution:**
```bash
# Check .env.images exists
ls -la .env.images

# Verify contents
cat .env.images

# Make sure no extra spaces around = sign
# WRONG: IMAGE_SEARCH_SUPABASE_URL = https://...
# RIGHT: IMAGE_SEARCH_SUPABASE_URL=https://...
```

### Error: "relation image_subjects does not exist"

**Problem:** Database schema not applied

**Solution:**
- Go back to Supabase SQL Editor
- Run `database/image_search_schema.sql` again
- Check for error messages

### Error: "No module named 'supabase'"

**Problem:** Dependencies not installed

**Solution:**
```bash
pip install supabase python-dotenv
```

## Next Steps

Once setup is complete:

1. **Read the full documentation:** `IMAGE_SEARCH_README.md`
2. **Try examples:** `python examples/image_search_examples.py`
3. **Process your roster:**
   ```bash
   # Create roster file
   echo "Player Name 1" > roster.txt
   echo "Player Name 2" >> roster.txt

   # Run batch search
   python image_search_cli.py batch-file roster.txt --concurrent 5
   ```

## Quick Reference

### CLI Commands

```bash
# Single search
python image_search_cli.py search "Player Name" --max-results 20

# Batch search
python image_search_cli.py batch "Player1,Player2,Player3" --concurrent 5

# Get URLs
python image_search_cli.py get "Player Name"

# Statistics
python image_search_cli.py stats "Player Name"
```

### Python API

```python
from python.src.tools.image_search_manager import ImageSearchManager

manager = ImageSearchManager()

# Search and save
result = await manager.search_and_save("Cal Raleigh", "Cal Raleigh baseball", 20)

# Retrieve
urls = await manager.get_urls("Cal Raleigh")
```

## Support

If you encounter issues:

1. Check this guide's troubleshooting section
2. Verify Supabase project is active (not paused)
3. Check `.env.images` configuration
4. Review logs for detailed error messages
