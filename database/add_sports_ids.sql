-- Add sports league ID columns to image_subjects table
-- Run this in your Supabase SQL Editor for the image search database

ALTER TABLE image_subjects
ADD COLUMN IF NOT EXISTS mlb_id INTEGER,
ADD COLUMN IF NOT EXISTS nfl_id INTEGER;

-- Create indexes for fast lookups by ID
CREATE INDEX IF NOT EXISTS idx_subjects_mlb_id ON image_subjects(mlb_id) WHERE mlb_id IS NOT NULL;
CREATE INDEX IF NOT EXISTS idx_subjects_nfl_id ON image_subjects(nfl_id) WHERE nfl_id IS NOT NULL;

-- Add comments
COMMENT ON COLUMN image_subjects.mlb_id IS 'MLB player ID from MLB database';
COMMENT ON COLUMN image_subjects.nfl_id IS 'NFL player ID from NFL database';
