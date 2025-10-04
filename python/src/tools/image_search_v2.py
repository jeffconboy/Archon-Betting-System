"""
Alternative high-resolution image search using direct HTML parsing.

This approach scrapes Google Images metadata to find original source URLs.
"""

import asyncio
import logging
import re
import json
from typing import List
from urllib.parse import urlencode, unquote

from crawl4ai import AsyncWebCrawler, BrowserConfig, CrawlerRunConfig, CacheMode

logger = logging.getLogger(__name__)


class HighResImageSearcher:
    """
    Scrapes high-resolution image URLs from Google Images by parsing metadata.
    """

    def __init__(self, headless: bool = True):
        self.browser_config = BrowserConfig(
            headless=headless,
            enable_stealth=False,
            viewport_width=1920,
            viewport_height=1080
        )

    async def search(self, query: str, max_images: int = 20) -> List[str]:
        """
        Search for high-resolution images.

        Args:
            query: Search term
            max_images: Maximum number of URLs to extract

        Returns:
            List of original high-resolution image URLs
        """
        search_url = f"https://www.google.com/search?{urlencode({'q': query, 'tbm': 'isch'})}"

        async with AsyncWebCrawler(config=self.browser_config) as crawler:
            config = CrawlerRunConfig(
                cache_mode=CacheMode.BYPASS,
                page_timeout=30000,
                delay_before_return_html=3.0
            )

            result = await crawler.arun(search_url, config=config)

            if not result.success:
                raise Exception(f"Crawl failed: {result.error_message}")

            return self._extract_original_urls(result.html, max_images)

    def _extract_original_urls(self, html: str, max_images: int) -> List[str]:
        """
        Extract original image URLs from Google Images HTML.

        Google Images embeds image metadata in JavaScript objects in the HTML.
        We parse these to find the original source URLs.
        """
        image_urls = []

        # Pattern 1: Look for image URLs in the AF_initDataCallback data structures
        # Google stores image metadata in these JavaScript variables
        pattern1 = r'"([^"]*?)",[^,]*?,\["(https?://[^"]+\.(?:jpg|jpeg|png|webp)[^"]*?)"'

        # Pattern 2: Look for ou= parameters which contain original URLs
        pattern2 = r'ou=(https?://[^&\s]+\.(?:jpg|jpeg|png|webp)[^&\s]*)'

        # Pattern 3: Direct image URLs that aren't Google's thumbnails
        pattern3 = r'https?://(?!encrypted-tbn)[^\s"<>]+\.(?:jpg|jpeg|png|webp)'

        all_matches = []

        # Try pattern 1
        for match in re.finditer(pattern1, html):
            url = match.group(2)
            if url and 'encrypted-tbn' not in url:
                all_matches.append(url)

        # Try pattern 2 - ou= parameters
        for match in re.finditer(pattern2, html):
            url = unquote(match.group(1))
            if url and 'encrypted-tbn' not in url:
                all_matches.append(url)

        # Try pattern 3 - direct URLs
        for match in re.finditer(pattern3, html):
            url = match.group(0)
            # Clean up common suffixes
            url = url.rstrip('",;\\')
            if url and len(url) > 20:  # Filter out tiny fragments
                all_matches.append(url)

        # Deduplicate while preserving order
        seen = set()
        for url in all_matches:
            if url not in seen and len(image_urls) < max_images:
                seen.add(url)
                image_urls.append(url)
                logger.info(f"Found: {url[:80]}")

        return image_urls


async def search_highres_images(query: str, max_images: int = 20) -> List[str]:
    """
    Convenience function to search for high-resolution images.

    Args:
        query: Search term
        max_images: Maximum URLs to return

    Returns:
        List of original high-resolution image URLs

    Example:
        urls = await search_highres_images("Cal Raleigh baseball", max_images=10)
    """
    searcher = HighResImageSearcher()
    return await searcher.search(query, max_images)
