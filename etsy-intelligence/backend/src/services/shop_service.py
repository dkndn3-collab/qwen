"""
Shop service for analyzing Etsy shops.

This service handles shop analysis, metrics calculation, and competitor discovery.
"""

from typing import Dict, List, Any, Optional
from datetime import datetime

from ..providers.interfaces import EtsyProviderInterface, KeywordProviderInterface


class ShopService:
    """Service for shop-related operations."""

    def __init__(self, etsy_provider: EtsyProviderInterface, keyword_provider: KeywordProviderInterface):
        self.etsy_provider = etsy_provider
        self.keyword_provider = keyword_provider

    async def analyze_shop(self, shop_name: str) -> Dict[str, Any]:
        """
        Perform comprehensive shop analysis.

        Returns:
            Complete shop analysis including metrics, products, and keywords.
        """
        # Get shop info
        shop_info = await self.etsy_provider.get_shop_info(shop_name)

        # Get shop products
        products = await self.etsy_provider.get_shop_products(shop_name, limit=20)

        # Get competitors
        competitors = await self.etsy_provider.get_competitors(shop_name, limit=5)

        # Analyze top keywords
        keyword_analysis = []
        for keyword in shop_info.get("top_keywords", [])[:5]:
            metrics = await self.keyword_provider.get_keyword_metrics(keyword)
            keyword_analysis.append(metrics)

        # Calculate performance score
        performance_score = self._calculate_performance_score(shop_info["metrics"])

        return {
            "shop": shop_info,
            "products": products,
            "competitors": competitors,
            "keyword_analysis": keyword_analysis,
            "performance_score": performance_score,
            "analysis_date": datetime.now().isoformat(),
        }

    def _calculate_performance_score(self, metrics: Dict[str, Any]) -> float:
        """
        Calculate overall shop performance score (0-100).

        Factors:
        - Sales volume
        - Review count and rating
        - Conversion rate
        - Product count
        """
        # Normalize metrics
        sales_score = min(metrics["total_sales"] / 10000 * 40, 40)  # Max 40 points
        review_score = min(metrics["total_reviews"] / 2000 * 20, 20)  # Max 20 points
        rating_score = (metrics["average_rating"] / 5) * 20  # Max 20 points
        conversion_score = min(metrics["conversion_rate"] / 5 * 20, 20)  # Max 20 points

        total = sales_score + review_score + rating_score + conversion_score
        return round(min(total, 100), 1)

    async def get_shop_products(self, shop_name: str, limit: int = 50) -> List[Dict[str, Any]]:
        """Get products from a shop."""
        return await self.etsy_provider.get_shop_products(shop_name, limit)

    async def find_competitors(self, shop_name: str, limit: int = 5) -> List[Dict[str, Any]]:
        """Find competing shops."""
        return await self.etsy_provider.get_competitors(shop_name, limit)

    async def extract_shop_keywords(self, shop_name: str) -> List[Dict[str, Any]]:
        """Extract and analyze keywords used by a shop."""
        shop_info = await self.etsy_provider.get_shop_info(shop_name)
        products = await self.etsy_provider.get_shop_products(shop_name, limit=50)

        # Collect all tags from products
        all_tags = []
        for product in products:
            all_tags.extend(product.get("tags", []))

        # Count tag frequency
        tag_counts = {}
        for tag in all_tags:
            tag_lower = tag.lower()
            tag_counts[tag_lower] = tag_counts.get(tag_lower, 0) + 1

        # Get metrics for top tags
        keywords = []
        for tag, count in sorted(tag_counts.items(), key=lambda x: x[1], reverse=True)[:20]:
            try:
                metrics = await self.keyword_provider.get_keyword_metrics(tag)
                keywords.append({
                    "keyword": tag,
                    "usage_count": count,
                    **metrics
                })
            except ValueError:
                # Keyword not in mock data, create basic entry
                keywords.append({
                    "keyword": tag,
                    "usage_count": count,
                    "search_volume": 0,
                    "competition": 0,
                    "opportunity_score": 0,
                })

        return keywords
