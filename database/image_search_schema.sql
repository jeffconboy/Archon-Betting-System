-- Image Search Storage Database Schema
-- Fresh Supabase database for storing image search results
-- Optimized for thousands of subjects with thousands of URLs

-- Enable UUID extension if not already enabled
CREATE EXTENSION IF NOT EXISTS "uuid-ossp";

-- Table 1: Image Subjects (Players, Teams, etc.)
-- Normalized storage of subjects to avoid string repetition
CREATE TABLE image_subjects (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    name TEXT NOT NULL UNIQUE,
    category TEXT DEFAULT 'player',
    metadata JSONB DEFAULT '{}',
    created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
    updated_at TIMESTAMP WITH TIME ZONE DEFAULT NOW()
);

-- Indexes for fast lookups
CREATE INDEX idx_subjects_name ON image_subjects(name);
CREATE INDEX idx_subjects_category ON image_subjects(category);
CREATE INDEX idx_subjects_metadata ON image_subjects USING GIN(metadata);

-- Table 2: Image Searches
-- Track each search operation
CREATE TABLE image_searches (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    subject_id UUID NOT NULL REFERENCES image_subjects(id) ON DELETE CASCADE,
    query TEXT NOT NULL,
    max_results INTEGER NOT NULL,
    actual_results INTEGER DEFAULT 0,
    search_metadata JSONB DEFAULT '{}',
    created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW()
);

-- Indexes for search history and filtering
CREATE INDEX idx_searches_subject_id ON image_searches(subject_id);
CREATE INDEX idx_searches_created_at ON image_searches(created_at DESC);
CREATE INDEX idx_searches_query ON image_searches(query);

-- Table 3: Image URLs (Deduplicated)
-- Store each unique URL only once
CREATE TABLE image_urls (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    url TEXT NOT NULL,
    url_hash TEXT NOT NULL UNIQUE,
    source_domain TEXT,
    metadata JSONB DEFAULT '{}',
    discovered_at TIMESTAMP WITH TIME ZONE DEFAULT NOW()
);

-- Indexes for deduplication and lookups
CREATE UNIQUE INDEX idx_urls_hash ON image_urls(url_hash);
CREATE INDEX idx_urls_domain ON image_urls(source_domain);
CREATE INDEX idx_urls_discovered ON image_urls(discovered_at DESC);

-- Table 4: Search Results (Junction Table)
-- Links searches to URLs with additional context
CREATE TABLE search_results (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    search_id UUID NOT NULL REFERENCES image_searches(id) ON DELETE CASCADE,
    url_id UUID NOT NULL REFERENCES image_urls(id) ON DELETE CASCADE,
    position INTEGER NOT NULL,
    relevance_score FLOAT,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW(),

    -- Prevent duplicate URL entries in same search
    UNIQUE(search_id, url_id)
);

-- Indexes for efficient queries
CREATE INDEX idx_search_results_search_id ON search_results(search_id);
CREATE INDEX idx_search_results_url_id ON search_results(url_id);
CREATE INDEX idx_search_results_position ON search_results(search_id, position);

-- Function: Update timestamp on row modification
CREATE OR REPLACE FUNCTION update_updated_at_column()
RETURNS TRIGGER AS $$
BEGIN
    NEW.updated_at = NOW();
    RETURN NEW;
END;
$$ LANGUAGE plpgsql;

-- Trigger: Auto-update updated_at on image_subjects
CREATE TRIGGER update_subjects_updated_at
    BEFORE UPDATE ON image_subjects
    FOR EACH ROW
    EXECUTE FUNCTION update_updated_at_column();

-- View: Subject Search Summary
-- Quick stats per subject
CREATE OR REPLACE VIEW subject_search_summary AS
SELECT
    s.id,
    s.name,
    s.category,
    COUNT(DISTINCT iss.id) as total_searches,
    COUNT(DISTINCT sr.url_id) as unique_urls,
    MAX(iss.created_at) as last_search_at
FROM image_subjects s
LEFT JOIN image_searches iss ON s.id = iss.subject_id
LEFT JOIN search_results sr ON iss.id = sr.search_id
GROUP BY s.id, s.name, s.category;

-- View: Latest Search Results
-- Most recent search results for each subject
CREATE OR REPLACE VIEW latest_search_results AS
WITH latest_searches AS (
    SELECT DISTINCT ON (subject_id)
        id,
        subject_id,
        query,
        actual_results,
        created_at
    FROM image_searches
    ORDER BY subject_id, created_at DESC
)
SELECT
    ls.subject_id,
    s.name as subject_name,
    ls.query,
    ls.created_at as search_date,
    sr.position,
    u.url,
    u.source_domain
FROM latest_searches ls
JOIN image_subjects s ON ls.subject_id = s.id
JOIN search_results sr ON ls.id = sr.search_id
JOIN image_urls u ON sr.url_id = u.id
ORDER BY ls.subject_id, sr.position;

-- Comments for documentation
COMMENT ON TABLE image_subjects IS 'Normalized subjects (players, teams, etc.) to avoid string duplication';
COMMENT ON TABLE image_searches IS 'Search operations tracking with metadata';
COMMENT ON TABLE image_urls IS 'Deduplicated image URLs - each URL stored once';
COMMENT ON TABLE search_results IS 'Junction table linking searches to URLs with ranking';

COMMENT ON COLUMN image_urls.url_hash IS 'MD5 hash of URL for fast deduplication lookups';
COMMENT ON COLUMN search_results.position IS 'Search result ranking (1-20)';
COMMENT ON COLUMN search_results.relevance_score IS 'Future: ML-based relevance scoring';
