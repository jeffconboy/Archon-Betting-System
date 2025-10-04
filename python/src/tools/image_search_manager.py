"""
Image Search Manager

High-level interface for searching and storing image URLs.
Integrates HighResImageSearcher with ImageSearchStorageService.
"""

import asyncio
import logging
from typing import List, Dict, Any, Optional
from supabase import create_client

from .image_search_v2 import HighResImageSearcher
from .image_search_storage_service import ImageSearchStorageService
from .image_search_config import ImageSearchConfig
from .image_validator import ImageValidator

logger = logging.getLogger(__name__)


class ImageSearchManager:
    """
    High-level manager for image search and storage operations.

    Combines:
    - HighResImageSearcher: Extracts URLs from Google Images
    - ImageSearchStorageService: Stores URLs in Supabase database

    Example:
        manager = ImageSearchManager()

        # Single search
        search_id = await manager.search_and_save(
            "Cal Raleigh",
            "Cal Raleigh baseball",
            max_results=20
        )

        # Bulk search
        results = await manager.search_and_save_batch([
            {"subject": "Cal Raleigh", "query": "Cal Raleigh baseball"},
            {"subject": "Julio Rodriguez", "query": "Julio Rodriguez baseball"}
        ], max_concurrent=5)

        # Retrieve
        urls = await manager.get_urls("Cal Raleigh")
    """

    def __init__(
        self,
        supabase_url: Optional[str] = None,
        supabase_key: Optional[str] = None
    ):
        """
        Initialize the manager.

        Args:
            supabase_url: Supabase project URL (defaults to config)
            supabase_key: Supabase service key (defaults to config)
        """
        # Validate config
        is_valid, error_msg = ImageSearchConfig.validate()
        if not is_valid:
            raise ValueError(f"Invalid configuration: {error_msg}")

        # Use provided credentials or fall back to config
        url = supabase_url or ImageSearchConfig.SUPABASE_URL
        key = supabase_key or ImageSearchConfig.SUPABASE_KEY

        # Initialize Supabase client
        self.supabase = create_client(url, key)

        # Initialize services
        self.searcher = HighResImageSearcher(headless=True)
        self.storage = ImageSearchStorageService(self.supabase)
        self.validator = ImageValidator(min_width=1200, min_height=800)

        logger.info("ImageSearchManager initialized with validation (1200×800 min)")

    async def search_and_save(
        self,
        subject: str,
        query: str,
        max_results: Optional[int] = None,
        subject_metadata: Optional[Dict[str, Any]] = None,
        category: str = "player",
        mlb_id: Optional[int] = None,
        nfl_id: Optional[int] = None
    ) -> Dict[str, Any]:
        """
        Search for images and save to database in one operation.

        Args:
            subject: Subject name (e.g., "Cal Raleigh")
            query: Search query (e.g., "Cal Raleigh baseball")
            max_results: Max URLs to extract (default from config)
            subject_metadata: Optional metadata for subject
            category: Subject category (default: "player")
            mlb_id: Optional MLB player ID
            nfl_id: Optional NFL player ID

        Returns:
            Dict with search_id, url_count, subject

        Example:
            result = await manager.search_and_save(
                "Cal Raleigh",
                "Cal Raleigh baseball",
                max_results=20,
                mlb_id=669193
            )
            # {'search_id': 'uuid', 'url_count': 18, 'subject': 'Cal Raleigh'}
        """
        max_results = max_results or ImageSearchConfig.DEFAULT_MAX_RESULTS

        logger.info(f"Searching and saving: {subject} (query: {query})")

        # Step 1: Search for images
        try:
            urls = await self.searcher.search(query, max_images=max_results)
            logger.info(f"Found {len(urls)} URLs for {subject}")
        except Exception as e:
            logger.error(f"Search failed for {subject}: {e}")
            raise

        # Step 2: Validate image dimensions
        try:
            valid_urls = await self.validator.filter_valid_urls(urls, max_concurrent=10)
            logger.info(f"Validated: {len(valid_urls)}/{len(urls)} high-res for {subject}")
        except Exception as e:
            logger.error(f"Validation failed for {subject}: {e}")
            raise

        # Step 3: Save to database
        try:
            search_id = await self.storage.save_search(
                subject=subject,
                query=query,
                urls=valid_urls,
                subject_metadata=subject_metadata,
                category=category,
                mlb_id=mlb_id,
                nfl_id=nfl_id
            )
        except Exception as e:
            logger.error(f"Storage failed for {subject}: {e}")
            raise

        return {
            "search_id": search_id,
            "url_count": len(valid_urls),
            "urls_searched": len(urls),
            "subject": subject,
            "query": query
        }

    async def search_and_save_batch(
        self,
        queries: List[Dict[str, Any]],
        max_results: Optional[int] = None,
        max_concurrent: Optional[int] = None
    ) -> List[Dict[str, Any]]:
        """
        Search and save multiple subjects in parallel.

        Args:
            queries: List of dicts with keys:
                - subject: str (required)
                - query: str (required)
                - subject_metadata: Dict (optional)
                - category: str (optional, default: "player")
            max_results: Max URLs per query (default from config)
            max_concurrent: Max concurrent searches (default from config)

        Returns:
            List of result dicts with search_id, url_count, subject

        Example:
            results = await manager.search_and_save_batch([
                {"subject": "Cal Raleigh", "query": "Cal Raleigh baseball"},
                {"subject": "Julio Rodriguez", "query": "Julio Rodriguez baseball"}
            ], max_concurrent=5)
        """
        max_results = max_results or ImageSearchConfig.DEFAULT_MAX_RESULTS
        max_concurrent = max_concurrent or ImageSearchConfig.MAX_CONCURRENT

        logger.info(f"Batch searching {len(queries)} subjects with max_concurrent={max_concurrent}")

        # Create semaphore for concurrency control
        semaphore = asyncio.Semaphore(max_concurrent)

        async def search_one(config: Dict[str, Any]) -> Dict[str, Any]:
            """Search and extract URLs for one subject."""
            async with semaphore:
                subject = config["subject"]
                query = config["query"]

                try:
                    urls = await self.searcher.search(query, max_images=max_results)
                    logger.info(f"✓ {subject}: Found {len(urls)} URLs")

                    return {
                        "subject": subject,
                        "query": query,
                        "urls": urls,
                        "subject_metadata": config.get("subject_metadata", {}),
                        "category": config.get("category", "player"),
                        "success": True
                    }
                except Exception as e:
                    logger.error(f"✗ {subject}: Search failed - {e}")
                    return {
                        "subject": subject,
                        "query": query,
                        "urls": [],
                        "success": False,
                        "error": str(e)
                    }

        # Execute all searches concurrently (with semaphore limit)
        search_results = await asyncio.gather(*[
            search_one(q) for q in queries
        ])

        # Filter successful results
        successful = [r for r in search_results if r["success"]]
        failed = [r for r in search_results if not r["success"]]

        if failed:
            logger.warning(f"{len(failed)} searches failed: {[r['subject'] for r in failed]}")

        # Batch save all successful results
        if successful:
            logger.info(f"Batch saving {len(successful)} successful searches to database")
            search_ids = await self.storage.save_batch(successful)

            # Add search_ids to results
            for i, result in enumerate(successful):
                result["search_id"] = search_ids[i]
                result["url_count"] = len(result["urls"])
                del result["urls"]  # Remove URLs from response (too large)
                del result["success"]
        else:
            logger.warning("No successful searches to save")

        # Combine successful and failed results
        all_results = []
        success_idx = 0
        for result in search_results:
            if result["success"]:
                all_results.append(successful[success_idx])
                success_idx += 1
            else:
                all_results.append({
                    "subject": result["subject"],
                    "query": result["query"],
                    "error": result["error"],
                    "url_count": 0
                })

        logger.info(f"Batch complete: {len(successful)} saved, {len(failed)} failed")
        return all_results

    async def get_urls(
        self,
        subject: str,
        limit: Optional[int] = None
    ) -> List[str]:
        """
        Get URLs from latest search for a subject.

        Args:
            subject: Subject name
            limit: Optional limit on number of URLs

        Returns:
            List of image URLs

        Example:
            urls = await manager.get_urls("Cal Raleigh", limit=10)
            # ['https://mlb.com/...', 'https://reuters.com/...', ...]
        """
        return await self.storage.get_urls_for_subject(subject, limit)

    async def get_all_urls(
        self,
        subject: str,
        limit: Optional[int] = None
    ) -> List[Dict[str, Any]]:
        """
        Get all unique URLs ever found for a subject (across all searches).

        Args:
            subject: Subject name
            limit: Optional limit

        Returns:
            List of dicts with url, source_domain, discovered_at
        """
        return await self.storage.get_all_urls_for_subject(subject, limit)

    async def get_urls_batch(
        self,
        subjects: List[str]
    ) -> Dict[str, List[str]]:
        """
        Get URLs for multiple subjects.

        Args:
            subjects: List of subject names

        Returns:
            Dict mapping subject name -> list of URLs

        Example:
            urls = await manager.get_urls_batch(["Cal Raleigh", "Julio Rodriguez"])
            # {
            #   "Cal Raleigh": ['url1', 'url2'],
            #   "Julio Rodriguez": ['url1', 'url2']
            # }
        """
        results = {}

        # Run queries concurrently
        tasks = [self.get_urls(subject) for subject in subjects]
        url_lists = await asyncio.gather(*tasks)

        for subject, urls in zip(subjects, url_lists):
            results[subject] = urls

        return results

    async def get_stats(self, subject: str) -> Dict[str, Any]:
        """
        Get search statistics for a subject.

        Args:
            subject: Subject name

        Returns:
            Dict with total_searches, unique_urls, last_search_at

        Example:
            stats = await manager.get_stats("Cal Raleigh")
            # {
            #   'total_searches': 3,
            #   'unique_urls': 45,
            #   'last_search_at': '2025-10-03T12:00:00Z'
            # }
        """
        return await self.storage.get_search_stats(subject)
