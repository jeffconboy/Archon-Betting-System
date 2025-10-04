"""
Configuration for image search storage system.

Loads environment variables from .env.images file.
"""

import os
from pathlib import Path
from dotenv import load_dotenv

# Load .env.images from project root
project_root = Path(__file__).parent.parent.parent.parent
env_path = project_root / ".env.images"

if env_path.exists():
    load_dotenv(env_path)


class ImageSearchConfig:
    """Configuration for image search storage system."""

    # Supabase connection
    SUPABASE_URL: str = os.getenv("IMAGE_SEARCH_SUPABASE_URL", "")
    SUPABASE_KEY: str = os.getenv("IMAGE_SEARCH_SUPABASE_KEY", "")

    # Search defaults
    MAX_CONCURRENT: int = int(os.getenv("IMAGE_SEARCH_MAX_CONCURRENT", "5"))
    DEFAULT_MAX_RESULTS: int = int(os.getenv("IMAGE_SEARCH_DEFAULT_MAX_RESULTS", "20"))
    MIN_IMAGE_WIDTH: int = int(os.getenv("IMAGE_SEARCH_MIN_IMAGE_WIDTH", "400"))

    @classmethod
    def validate(cls) -> tuple[bool, str]:
        """
        Validate configuration.

        Returns:
            Tuple of (is_valid, error_message)
        """
        if not cls.SUPABASE_URL:
            return False, "IMAGE_SEARCH_SUPABASE_URL not set in .env.images"

        if not cls.SUPABASE_KEY:
            return False, "IMAGE_SEARCH_SUPABASE_KEY not set in .env.images"

        if not cls.SUPABASE_URL.startswith("https://"):
            return False, f"Invalid SUPABASE_URL: {cls.SUPABASE_URL}"

        return True, ""

    @classmethod
    def get_supabase_config(cls) -> dict:
        """Get Supabase connection configuration."""
        return {
            "url": cls.SUPABASE_URL,
            "key": cls.SUPABASE_KEY
        }


# Validate on import (optional - can be disabled for testing)
if __name__ != "__main__":
    is_valid, error_msg = ImageSearchConfig.validate()
    if not is_valid and env_path.exists():
        print(f"⚠️  Image Search Config Warning: {error_msg}")
