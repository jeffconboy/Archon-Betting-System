"""
Image URL Validator

Validates image URLs by checking actual dimensions without full download.
Uses HEAD requests and partial downloads to verify image quality.
"""

import aiohttp
import asyncio
from io import BytesIO
from PIL import Image
from typing import List, Dict, Tuple, Optional
import logging

logger = logging.getLogger(__name__)


class ImageValidator:
    """Validates image URLs for minimum dimensions."""

    def __init__(
        self,
        min_width: int = 1200,
        min_height: int = 800,
        timeout: int = 10
    ):
        """
        Initialize validator.

        Args:
            min_width: Minimum image width in pixels
            min_height: Minimum image height in pixels
            timeout: Request timeout in seconds
        """
        self.min_width = min_width
        self.min_height = min_height
        self.timeout = aiohttp.ClientTimeout(total=timeout)
        self.headers = {
            'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36'
        }

    async def validate_url(self, url: str) -> Tuple[bool, Optional[Dict]]:
        """
        Validate a single image URL.

        Args:
            url: Image URL to validate

        Returns:
            Tuple of (is_valid, metadata_dict)
            metadata_dict contains: width, height, format, size_bytes
        """
        try:
            async with aiohttp.ClientSession(
                timeout=self.timeout,
                headers=self.headers
            ) as session:
                # Try to get image dimensions
                async with session.get(url, ssl=False) as response:
                    if response.status != 200:
                        logger.debug(f"Bad status {response.status}: {url[:60]}")
                        return False, None

                    # Read first 50KB to get dimensions (enough for header data)
                    chunk_size = 50 * 1024
                    data = await response.content.read(chunk_size)

                    # Try to open with PIL
                    try:
                        img = Image.open(BytesIO(data))
                        width, height = img.size
                        img_format = img.format

                        # Check dimensions
                        is_valid = width >= self.min_width and height >= self.min_height

                        metadata = {
                            'width': width,
                            'height': height,
                            'format': img_format,
                            'size_bytes': response.headers.get('Content-Length')
                        }

                        if is_valid:
                            logger.debug(f"✓ Valid {width}×{height}: {url[:60]}")
                        else:
                            logger.debug(f"✗ Too small {width}×{height}: {url[:60]}")

                        return is_valid, metadata

                    except Exception as e:
                        logger.debug(f"Can't read image {url[:60]}: {e}")
                        return False, None

        except asyncio.TimeoutError:
            logger.debug(f"Timeout: {url[:60]}")
            return False, None
        except Exception as e:
            logger.debug(f"Error validating {url[:60]}: {e}")
            return False, None

    async def validate_urls(
        self,
        urls: List[str],
        max_concurrent: int = 10
    ) -> List[Dict]:
        """
        Validate multiple URLs in parallel.

        Args:
            urls: List of image URLs
            max_concurrent: Max concurrent validation requests

        Returns:
            List of dicts with: url, valid, width, height, format
        """
        semaphore = asyncio.Semaphore(max_concurrent)

        async def validate_with_semaphore(url: str):
            async with semaphore:
                is_valid, metadata = await self.validate_url(url)
                return {
                    'url': url,
                    'valid': is_valid,
                    'width': metadata.get('width') if metadata else None,
                    'height': metadata.get('height') if metadata else None,
                    'format': metadata.get('format') if metadata else None
                }

        results = await asyncio.gather(
            *[validate_with_semaphore(url) for url in urls],
            return_exceptions=True
        )

        # Filter out exceptions
        valid_results = []
        for r in results:
            if isinstance(r, dict):
                valid_results.append(r)

        return valid_results

    async def filter_valid_urls(
        self,
        urls: List[str],
        max_concurrent: int = 10
    ) -> List[str]:
        """
        Filter URLs to only valid high-resolution images.

        Args:
            urls: List of image URLs
            max_concurrent: Max concurrent validation requests

        Returns:
            List of valid URLs only
        """
        results = await self.validate_urls(urls, max_concurrent)
        valid_urls = [r['url'] for r in results if r['valid']]

        logger.info(
            f"Validated {len(urls)} URLs: "
            f"{len(valid_urls)} valid ({len(valid_urls)/len(urls)*100:.1f}%)"
        )

        return valid_urls
