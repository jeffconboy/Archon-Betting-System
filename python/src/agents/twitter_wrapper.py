"""
Twitter Agent Wrapper for Archon Integration.

This wrapper integrates the OpenAI SDK Twitter agent with Archon's
agent service architecture, providing compatibility with the existing
agent framework.
"""

import json
import logging
import os
import sys
from pathlib import Path
from typing import Any

# Add twitter_scraper to path
twitter_scraper_path = Path(__file__).parent.parent.parent.parent / "twitter_scraper"
sys.path.insert(0, str(twitter_scraper_path))

from twitter_scraper.agents.models import TwitterSearchRequest
from twitter_scraper.agents.twitter_agent import TwitterAgent

logger = logging.getLogger(__name__)


class TwitterAgentWrapper:
    """
    Wrapper to integrate OpenAI Twitter agent with Archon service.

    This class provides an interface compatible with Archon's agent
    service while delegating actual functionality to the Twitter agent.
    """

    def __init__(self, model: str = None):
        """
        Initialize the Twitter agent wrapper.

        Args:
            model: OpenAI model to use (defaults to env var or gpt-4o)
        """
        self.model = model or os.getenv("TWITTER_AGENT_MODEL", "gpt-4o")
        self.twitter_agent = None
        self.initialized = False

    async def _ensure_initialized(self):
        """Ensure the Twitter agent is initialized."""
        if not self.initialized:
            self.twitter_agent = TwitterAgent(model=self.model)
            await self.twitter_agent.scraper.start()
            self.initialized = True

    def _deps_to_context(self, deps: Any) -> dict[str, Any]:
        """
        Convert Archon dependencies to context for Twitter agent.

        Args:
            deps: Archon dependencies object

        Returns:
            Dictionary of context parameters
        """
        context = {}

        # Extract relevant fields from deps if available
        if hasattr(deps, '__dict__'):
            dep_dict = deps.__dict__
            if 'max_tweets' in dep_dict:
                context['max_tweets'] = dep_dict['max_tweets']
            if 'search_type' in dep_dict:
                context['search_type'] = dep_dict['search_type']
            if 'analysis_type' in dep_dict:
                context['analysis_type'] = dep_dict['analysis_type']

        return context

    async def run(self, prompt: str, deps: Any = None) -> dict[str, Any]:
        """
        Run the Twitter agent with a prompt.

        Compatible with Archon agent interface.

        Args:
            prompt: Natural language query or instruction
            deps: Optional Archon dependencies

        Returns:
            Dictionary with agent response
        """
        try:
            # Ensure agent is initialized
            await self._ensure_initialized()

            # Convert dependencies to context
            context = self._deps_to_context(deps) if deps else {}

            # Check if this is a structured request
            if prompt.startswith('{"') and prompt.endswith('}'):
                try:
                    # Try to parse as JSON for structured requests
                    request_data = json.loads(prompt)

                    # Handle different request types
                    if 'query' in request_data:
                        # This is a search request
                        search_request = TwitterSearchRequest(**request_data)
                        result = await self.twitter_agent.search(search_request)
                        return {
                            "success": result.success,
                            "data": result.dict(),
                            "agent": "twitter"
                        }
                    elif 'handle' in request_data:
                        # This is a profile request
                        result = await self.twitter_agent.get_profile(request_data['handle'])
                        return {
                            "success": result.success,
                            "data": result.dict(),
                            "agent": "twitter"
                        }
                    elif 'tweets' in request_data and 'analysis_type' in request_data:
                        # This is an analysis request
                        result = await self.twitter_agent.analyze(
                            tweets=request_data['tweets'],
                            analysis_type=request_data.get('analysis_type', 'comprehensive')
                        )
                        return {
                            "success": result.success,
                            "data": result.dict(),
                            "agent": "twitter"
                        }
                except json.JSONDecodeError:
                    # Not JSON, treat as natural language
                    pass

            # Run as natural language query
            result = await self.twitter_agent.run(prompt, **context)

            # Format response for Archon
            if isinstance(result, dict):
                return {
                    "success": result.get("success", True),
                    "data": result,
                    "agent": "twitter"
                }
            else:
                return {
                    "success": True,
                    "data": {"response": str(result)},
                    "agent": "twitter"
                }

        except Exception as e:
            logger.error(f"Error in Twitter agent wrapper: {str(e)}")
            return {
                "success": False,
                "error": str(e),
                "agent": "twitter",
                "message": "Failed to execute Twitter agent"
            }

    async def run_stream(self, prompt: str, deps: Any = None):
        """
        Run the Twitter agent with streaming output.

        Compatible with Archon agent streaming interface.

        Args:
            prompt: Natural language query or instruction
            deps: Optional Archon dependencies

        Yields:
            Streaming response chunks
        """
        try:
            # Ensure agent is initialized
            await self._ensure_initialized()

            # Convert dependencies to context
            context = self._deps_to_context(deps) if deps else {}

            # Stream from Twitter agent
            async for chunk in self.twitter_agent.run_stream(prompt, **context):
                # Wrap chunk for Archon format
                if isinstance(chunk, dict):
                    yield {
                        "chunk": chunk,
                        "agent": "twitter"
                    }
                else:
                    yield {
                        "chunk": str(chunk),
                        "agent": "twitter"
                    }

        except Exception as e:
            logger.error(f"Error in Twitter agent streaming: {str(e)}")
            yield {
                "success": False,
                "error": str(e),
                "agent": "twitter",
                "message": "Failed to stream Twitter agent response"
            }

    async def search_twitter(self, query: str, max_tweets: int = 20, search_type: str = "top") -> dict[str, Any]:
        """
        Direct search method for MCP tool integration.

        Args:
            query: Search query
            max_tweets: Maximum tweets to return
            search_type: Search type (top/live)

        Returns:
            Dictionary with search results
        """
        try:
            await self._ensure_initialized()

            request = TwitterSearchRequest(
                query=query,
                max_tweets=max_tweets,
                search_type=search_type
            )

            result = await self.twitter_agent.search(request)

            return {
                "success": result.success,
                "data": result.dict(),
                "agent": "twitter"
            }

        except Exception as e:
            logger.error(f"Error in direct Twitter search: {str(e)}")
            return {
                "success": False,
                "error": str(e),
                "agent": "twitter"
            }

    async def get_profile(self, handle: str) -> dict[str, Any]:
        """
        Direct profile extraction method for MCP tool integration.

        Args:
            handle: Twitter handle

        Returns:
            Dictionary with profile data
        """
        try:
            await self._ensure_initialized()

            result = await self.twitter_agent.get_profile(handle)

            return {
                "success": result.success,
                "data": result.dict(),
                "agent": "twitter"
            }

        except Exception as e:
            logger.error(f"Error getting Twitter profile: {str(e)}")
            return {
                "success": False,
                "error": str(e),
                "agent": "twitter"
            }

    async def close(self):
        """Clean up resources."""
        if self.twitter_agent:
            await self.twitter_agent.close()
            self.initialized = False
