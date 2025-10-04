# Apply Database Schema - Quick Guide

## Step 1: Open Supabase SQL Editor

1. Go to: https://supabase.com/dashboard/project/znnxjvsvlhlurhcsudck
2. Click **"SQL Editor"** in the left sidebar
3. Click **"New Query"** button

## Step 2: Copy the Schema SQL

Open the file: `database/image_search_schema.sql`

Or copy from here:

```sql
-- Copy the entire contents of database/image_search_schema.sql
-- It starts with:
-- Enable UUID extension if not already enabled
CREATE EXTENSION IF NOT EXISTS "uuid-ossp";
...
```

## Step 3: Paste and Run

1. Paste the entire SQL into the SQL Editor
2. Click **"Run"** button (bottom right corner)
3. Wait for completion (~2 seconds)
4. You should see: "Success. No rows returned"

## Step 4: Verify Tables Created

1. Click **"Table Editor"** in left sidebar
2. You should now see 4 new tables:
   - `image_subjects`
   - `image_searches`
   - `image_urls`
   - `search_results`

## Step 5: Test the Setup

Run this command to test everything works:

```bash
python image_search_cli.py search "Cal Raleigh" --max-results 5
```

Expected output:
```
🔍 Searching for: Cal Raleigh
   Query: Cal Raleigh baseball
   Max results: 5

✅ Success!
   Search ID: [uuid]
   URLs found: [number]
```

## Troubleshooting

### If you see "relation does not exist"
- The schema wasn't applied correctly
- Go back to Step 1 and try again

### If you see "invalid configuration"
- Check that `.env.images` file exists
- Verify the credentials are correct

## You're Done!

Once the test passes, you're ready to:
- Process full rosters with `batch-file`
- Use the Python API
- Run all the examples

See `IMAGE_SEARCH_README.md` for full documentation.
