"""
Image Search Storage Service

Handles all database operations for storing and retrieving image search results.
Optimized for bulk operations and deduplication.
"""

import hashlib
import logging
from typing import List, Dict, Any, Optional
from urllib.parse import urlparse
from datetime import datetime

from supabase import Client as SupabaseClient

logger = logging.getLogger(__name__)


class ImageSearchStorageService:
    """
    Service for storing and retrieving image search results in Supabase.

    Features:
    - URL deduplication using hashes
    - Batch insert operations
    - Subject normalization
    - Search history tracking
    """

    def __init__(self, supabase_client: SupabaseClient):
        """
        Initialize storage service.

        Args:
            supabase_client: Configured Supabase client
        """
        self.supabase = supabase_client

    async def save_search(
        self,
        subject: str,
        query: str,
        urls: List[str],
        subject_metadata: Optional[Dict[str, Any]] = None,
        search_metadata: Optional[Dict[str, Any]] = None,
        category: str = "player",
        mlb_id: Optional[int] = None,
        nfl_id: Optional[int] = None
    ) -> str:
        """
        Save a single search with its URLs.

        Args:
            subject: Subject name (e.g., "Cal Raleigh")
            query: Search query used
            urls: List of image URLs found
            subject_metadata: Optional metadata for subject
            search_metadata: Optional metadata for search
            category: Subject category (default: "player")
            mlb_id: Optional MLB player ID
            nfl_id: Optional NFL player ID

        Returns:
            Search ID (UUID)
        """
        # Get or create subject
        subject_id = await self._get_or_create_subject(
            name=subject,
            category=category,
            metadata=subject_metadata or {},
            mlb_id=mlb_id,
            nfl_id=nfl_id
        )

        # Insert search record
        search_id = await self._insert_search(
            subject_id=subject_id,
            query=query,
            max_results=len(urls),
            actual_results=len(urls),
            metadata=search_metadata or {}
        )

        # Insert URLs with deduplication
        url_ids = await self._insert_urls_with_dedup(urls)

        # Link search to URLs
        await self._insert_search_results(search_id, url_ids)

        logger.info(f"Saved search {search_id} for {subject} with {len(urls)} URLs")
        return search_id

    async def save_batch(
        self,
        search_results: List[Dict[str, Any]]
    ) -> List[str]:
        """
        Save multiple searches in batch (optimized for performance).

        Args:
            search_results: List of dicts with keys:
                - subject: str
                - query: str
                - urls: List[str]
                - subject_metadata: Optional[Dict]
                - category: Optional[str]

        Returns:
            List of search IDs
        """
        logger.info(f"Batch saving {len(search_results)} searches")

        # Step 1: Get or create all subjects in batch
        subject_names = [r["subject"] for r in search_results]
        subject_ids = await self._get_or_create_subjects_batch(subject_names)

        # Step 2: Insert all search records
        search_records = []
        for i, result in enumerate(search_results):
            search_records.append({
                "subject_id": subject_ids[i],
                "query": result["query"],
                "max_results": len(result["urls"]),
                "actual_results": len(result["urls"]),
                "search_metadata": result.get("search_metadata", {})
            })

        search_ids = await self._insert_searches_batch(search_records)

        # Step 3: Collect all URLs and deduplicate
        all_urls = []
        for result in search_results:
            all_urls.extend(result["urls"])

        url_id_map = await self._insert_urls_batch_with_dedup(all_urls)

        # Step 4: Create search_results linkages
        linkages = []
        url_offset = 0

        for i, result in enumerate(search_results):
            urls = result["urls"]
            for position, url in enumerate(urls, start=1):
                url_id = url_id_map.get(url)
                if url_id:
                    linkages.append({
                        "search_id": search_ids[i],
                        "url_id": url_id,
                        "position": position
                    })

        await self._insert_search_results_batch(linkages)

        logger.info(f"Batch saved {len(search_ids)} searches successfully")
        return search_ids

    async def get_urls_for_subject(
        self,
        subject_name: str,
        limit: Optional[int] = None
    ) -> List[str]:
        """
        Get all URLs for a subject from their latest search.

        Args:
            subject_name: Subject name
            limit: Optional limit on number of URLs

        Returns:
            List of image URLs
        """
        # Get subject ID
        subject = (
            self.supabase.table("image_subjects")
            .select("id")
            .eq("name", subject_name)
            .execute()
        )

        if not subject.data:
            return []

        subject_id = subject.data[0]["id"]

        # Get latest search
        search = (
            self.supabase.table("image_searches")
            .select("id")
            .eq("subject_id", subject_id)
            .order("created_at", desc=True)
            .limit(1)
            .execute()
        )

        if not search.data:
            return []

        search_id = search.data[0]["id"]

        # Get URLs from search results
        query = (
            self.supabase.table("search_results")
            .select("url_id, position, image_urls(url)")
            .eq("search_id", search_id)
            .order("position")
        )

        if limit:
            query = query.limit(limit)

        results = query.execute()

        urls = [r["image_urls"]["url"] for r in results.data if r.get("image_urls")]
        return urls

    async def get_all_urls_for_subject(
        self,
        subject_name: str,
        limit: Optional[int] = None
    ) -> List[Dict[str, Any]]:
        """
        Get all unique URLs ever found for a subject (across all searches).

        Args:
            subject_name: Subject name
            limit: Optional limit

        Returns:
            List of dicts with url, source_domain, discovered_at
        """
        # Get subject ID
        subject = (
            self.supabase.table("image_subjects")
            .select("id")
            .eq("name", subject_name)
            .execute()
        )

        if not subject.data:
            return []

        subject_id = subject.data[0]["id"]

        # Get all search IDs for this subject
        searches = (
            self.supabase.table("image_searches")
            .select("id")
            .eq("subject_id", subject_id)
            .execute()
        )

        if not searches.data:
            return []

        search_ids = [s["id"] for s in searches.data]

        # Get all unique URLs from these searches
        query = (
            self.supabase.table("search_results")
            .select("url_id, image_urls(url, source_domain, discovered_at)")
            .in_("search_id", search_ids)
        )

        results = query.execute()

        # Deduplicate by URL
        seen = set()
        urls = []
        for r in results.data:
            if r.get("image_urls"):
                url = r["image_urls"]["url"]
                if url not in seen:
                    seen.add(url)
                    urls.append({
                        "url": url,
                        "source_domain": r["image_urls"].get("source_domain"),
                        "discovered_at": r["image_urls"].get("discovered_at")
                    })

                    if limit and len(urls) >= limit:
                        break

        return urls

    async def get_search_stats(self, subject_name: str) -> Dict[str, Any]:
        """
        Get statistics for a subject's searches.

        Args:
            subject_name: Subject name

        Returns:
            Dict with total_searches, unique_urls, last_search_at
        """
        result = (
            self.supabase.table("subject_search_summary")
            .select("*")
            .eq("name", subject_name)
            .execute()
        )

        if not result.data:
            return {
                "total_searches": 0,
                "unique_urls": 0,
                "last_search_at": None
            }

        return result.data[0]

    # Private helper methods

    async def _get_or_create_subject(
        self,
        name: str,
        category: str,
        metadata: Dict[str, Any],
        mlb_id: Optional[int] = None,
        nfl_id: Optional[int] = None
    ) -> str:
        """Get existing subject ID or create new subject."""
        # Try to get existing
        result = (
            self.supabase.table("image_subjects")
            .select("id")
            .eq("name", name)
            .execute()
        )

        if result.data:
            return result.data[0]["id"]

        # Create new
        insert_data = {
            "name": name,
            "category": category,
            "metadata": metadata
        }

        if mlb_id is not None:
            insert_data["mlb_id"] = mlb_id
        if nfl_id is not None:
            insert_data["nfl_id"] = nfl_id

        result = (
            self.supabase.table("image_subjects")
            .insert(insert_data)
            .execute()
        )

        return result.data[0]["id"]

    async def _get_or_create_subjects_batch(self, names: List[str]) -> List[str]:
        """Get or create multiple subjects in batch."""
        # Get existing subjects
        existing = (
            self.supabase.table("image_subjects")
            .select("id, name")
            .in_("name", names)
            .execute()
        )

        existing_map = {s["name"]: s["id"] for s in existing.data}

        # Find missing subjects
        missing_names = [n for n in names if n not in existing_map]

        # Insert missing subjects
        if missing_names:
            new_subjects = [
                {"name": name, "category": "player", "metadata": {}}
                for name in missing_names
            ]

            result = (
                self.supabase.table("image_subjects")
                .insert(new_subjects)
                .execute()
            )

            for subject in result.data:
                existing_map[subject["name"]] = subject["id"]

        # Return IDs in original order
        return [existing_map[name] for name in names]

    async def _insert_search(
        self,
        subject_id: str,
        query: str,
        max_results: int,
        actual_results: int,
        metadata: Dict[str, Any]
    ) -> str:
        """Insert a search record."""
        result = (
            self.supabase.table("image_searches")
            .insert({
                "subject_id": subject_id,
                "query": query,
                "max_results": max_results,
                "actual_results": actual_results,
                "search_metadata": metadata
            })
            .execute()
        )

        return result.data[0]["id"]

    async def _insert_searches_batch(self, searches: List[Dict[str, Any]]) -> List[str]:
        """Insert multiple search records in batch."""
        result = (
            self.supabase.table("image_searches")
            .insert(searches)
            .execute()
        )

        return [s["id"] for s in result.data]

    async def _insert_urls_with_dedup(self, urls: List[str]) -> List[str]:
        """
        Insert URLs with deduplication.

        Returns list of URL IDs in same order as input URLs.
        """
        if not urls:
            return []

        # Generate hashes and domains
        url_data = []
        url_hashes = []

        for url in urls:
            url_hash = hashlib.md5(url.encode()).hexdigest()
            url_hashes.append(url_hash)

            try:
                domain = urlparse(url).netloc
            except Exception:
                domain = None

            url_data.append({
                "url": url,
                "url_hash": url_hash,
                "source_domain": domain,
                "metadata": {}
            })

        # Check which URLs already exist
        existing = (
            self.supabase.table("image_urls")
            .select("id, url_hash")
            .in_("url_hash", url_hashes)
            .execute()
        )

        existing_map = {u["url_hash"]: u["id"] for u in existing.data}

        # Insert only new URLs
        new_urls = [
            data for data in url_data
            if data["url_hash"] not in existing_map
        ]

        if new_urls:
            result = (
                self.supabase.table("image_urls")
                .insert(new_urls)
                .execute()
            )

            for url in result.data:
                existing_map[url["url_hash"]] = url["id"]

        # Return URL IDs in original order
        return [existing_map[h] for h in url_hashes]

    async def _insert_urls_batch_with_dedup(self, urls: List[str]) -> Dict[str, str]:
        """
        Insert URLs in batch with deduplication.

        Returns dict mapping URL -> URL_ID.
        """
        # Same as _insert_urls_with_dedup but returns a map
        url_ids = await self._insert_urls_with_dedup(urls)

        return {url: url_id for url, url_id in zip(urls, url_ids)}

    async def _insert_search_results(
        self,
        search_id: str,
        url_ids: List[str]
    ) -> None:
        """Link a search to its URLs with positions."""
        linkages = [
            {
                "search_id": search_id,
                "url_id": url_id,
                "position": i + 1
            }
            for i, url_id in enumerate(url_ids)
        ]

        self.supabase.table("search_results").insert(linkages).execute()

    async def _insert_search_results_batch(
        self,
        linkages: List[Dict[str, Any]]
    ) -> None:
        """Insert search result linkages in batch."""
        if not linkages:
            return

        # Insert in chunks of 500 to avoid request size limits
        chunk_size = 500
        for i in range(0, len(linkages), chunk_size):
            chunk = linkages[i:i + chunk_size]
            self.supabase.table("search_results").insert(chunk).execute()
