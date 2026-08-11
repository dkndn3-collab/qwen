"""
Provider interfaces for Etsy data sources.

This module defines abstract base classes for data providers,
allowing easy switching between mock, API, and scraper implementations.
"""

from abc import ABC, abstractmethod
from typing import Dict, List, Any, Optional
from datetime import datetime


class EtsyProviderInterface(ABC):
    """Interface for Etsy shop and product data providers."""

    @abstractmethod
    async def get_shop_info(self, shop_name: str) -> Dict[str, Any]:
        """Get basic shop information."""
        pass

    @abstractmethod
    async def get_shop_products(self, shop_name: str, limit: int = 50) -> List[Dict[str, Any]]:
        """Get products from a shop."""
        pass

    @abstractmethod
    async def get_product_details(self, product_id: str) -> Dict[str, Any]:
        """Get detailed product information."""
        pass

    @abstractmethod
    async def search_shops(self, query: str, limit: int = 10) -> List[Dict[str, Any]]:
        """Search for shops by query."""
        pass

    @abstractmethod
    async def get_competitors(self, shop_name: str, limit: int = 5) -> List[Dict[str, Any]]:
        """Find competing shops."""
        pass


class KeywordProviderInterface(ABC):
    """Interface for keyword research data providers."""

    @abstractmethod
    async def get_keyword_metrics(self, keyword: str) -> Dict[str, Any]:
        """Get search volume, competition, and trend data for a keyword."""
        pass

    @abstractmethod
    async def get_related_keywords(self, keyword: str, limit: int = 20) -> List[Dict[str, Any]]:
        """Get related keyword suggestions."""
        pass

    @abstractmethod
    async def get_trending_keywords(self, category: Optional[str] = None, limit: int = 50) -> List[Dict[str, Any]]:
        """Get trending keywords overall or in a category."""
        pass

    @abstractmethod
    async def analyze_search_results(self, keyword: str, limit: int = 20) -> Dict[str, Any]:
        """Analyze search results for a keyword."""
        pass
