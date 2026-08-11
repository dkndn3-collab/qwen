"""
Opportunity service for discovering market opportunities.

This service identifies high-potential products, keywords, and market gaps.
"""

from typing import Dict, List, Any, Optional
from datetime import datetime

from ..providers.interfaces import EtsyProviderInterface, KeywordProviderInterface


class OpportunityService:
    """Service for opportunity discovery."""

    def __init__(self, etsy_provider: EtsyProviderInterface, keyword_provider: KeywordProviderInterface):
        self.etsy_provider = etsy_provider
        self.keyword_provider = keyword_provider

    async def find_opportunities(
        self,
        filters: Optional[Dict[str, Any]] = None,
        limit: int = 20
    ) -> Dict[str, Any]:
        """
        Find market opportunities based on filters.

        Filters can include:
        - category: Product category to focus on
        - min_search_volume: Minimum keyword search volume
        - max_competition: Maximum competition level (0-1)
        - min_trend: Minimum trend value
        - min_opportunity_score: Minimum opportunity score

        Returns:
            Ranked list of opportunities with scores
        """
        filters = filters or {}

        # Get trending keywords
        trending = await self.keyword_provider.get_trending_keywords(limit=50)

        opportunities = []

        for trend_data in trending:
            keyword = trend_data["keyword"]

            # Get detailed metrics
            metrics = await self.keyword_provider.get_keyword_metrics(keyword)

            # Apply filters
            if not self._matches_filters(metrics, filters):
                continue

            # Analyze search results
            search_analysis = await self.keyword_provider.analyze_search_results(keyword)

            # Calculate opportunity score
            opportunity_score = self._calculate_opportunity_score(
                search_volume=metrics.get("search_volume", 0),
                competition=metrics.get("competition", 0.5),
                trend=metrics.get("trend", 0),
                average_price=search_analysis.get("average_price", 50),
            )

            opportunities.append({
                "keyword": keyword,
                "search_volume": metrics.get("search_volume", 0),
                "competition": metrics.get("competition", 0.5),
                "trend": metrics.get("trend", 0),
                "cpc": metrics.get("cpc", 0),
                "average_price": search_analysis.get("average_price", 0),
                "opportunity_score": opportunity_score,
                "opportunity_level": self._get_opportunity_level(opportunity_score),
                "total_results": search_analysis.get("total_results", 0),
                "recommendation": self._generate_recommendation(opportunity_score, metrics),
            })

        # Sort by opportunity score
        opportunities.sort(key=lambda x: x["opportunity_score"], reverse=True)

        return {
            "opportunities": opportunities[:limit],
            "total_found": len(opportunities),
            "filters_applied": filters,
            "analysis_date": datetime.now().isoformat(),
        }

    def _matches_filters(self, metrics: Dict[str, Any], filters: Dict[str, Any]) -> bool:
        """Check if keyword metrics match the applied filters."""
        if "min_search_volume" in filters:
            if metrics.get("search_volume", 0) < filters["min_search_volume"]:
                return False

        if "max_competition" in filters:
            if metrics.get("competition", 1) > filters["max_competition"]:
                return False

        if "min_trend" in filters:
            if metrics.get("trend", 0) < filters["min_trend"]:
                return False

        if "min_opportunity_score" in filters:
            score = metrics.get("opportunity_score", 0)
            if score < filters["min_opportunity_score"]:
                return False

        if "category" in filters:
            # Category filtering would require additional data
            pass

        return True

    def _calculate_opportunity_score(
        self,
        search_volume: int,
        competition: float,
        trend: float,
        average_price: float,
        max_volume: int = 500000,
        max_price: float = 200
    ) -> float:
        """
        Calculate comprehensive opportunity score (0-100).

        Formula:
        Score = (SearchDemand × 0.3 + Trend × 0.2 + RevenuePotential × 0.3 + ClickPotential × 0.2)
                × CompetitionMultiplier

        Returns:
            Score from 0 to 100
        """
        # Search demand (0-30 points)
        demand_score = min(search_volume / max_volume * 30, 30)

        # Trend (0-20 points)
        # Normalize from [-0.5, 0.5] to [0, 20]
        trend_score = min(max((trend + 0.5) * 20, 0), 20)

        # Revenue potential (0-30 points)
        revenue_potential = search_volume * average_price
        max_revenue = max_volume * max_price
        revenue_score = min(revenue_potential / max_revenue * 30, 30)

        # Click potential (0-20 points) - based on CPC as proxy for commercial intent
        click_score = min(average_price / max_price * 20, 20)

        # Base score
        base_score = demand_score + trend_score + revenue_score + click_score

        # Competition multiplier (0.5 - 1.5)
        # Lower competition = higher multiplier
        competition_multiplier = 1.5 - competition

        final_score = base_score * competition_multiplier
        return round(min(max(final_score, 0), 100), 1)

    def _get_opportunity_level(self, score: float) -> str:
        """Get opportunity level label based on score."""
        if score >= 75:
            return "high"
        elif score >= 50:
            return "medium"
        else:
            return "low"

    def _generate_recommendation(self, score: float, metrics: Dict[str, Any]) -> str:
        """Generate actionable recommendation for an opportunity."""
        trend = metrics.get("trend", 0)
        competition = metrics.get("competition", 0.5)

        if score >= 75:
            if trend > 0.2:
                return "🚀 High-growth opportunity with strong upward trend. Enter market now."
            elif competition < 0.5:
                return "💎 Underserved market with low competition. Great entry point."
            else:
                return "⭐ Strong opportunity but competitive. Differentiate with quality."
        elif score >= 50:
            if trend > 0.1:
                return "📈 Growing market with moderate opportunity. Worth exploring."
            else:
                return "⚖️ Stable market opportunity. Good for steady income."
        else:
            if trend > 0.3:
                return "🌱 Emerging niche with high growth potential. Early adopter advantage."
            else:
                return "⚠️ Challenging market. Only pursue with unique value proposition."

    async def discover_product_opportunities(
        self,
        category: Optional[str] = None,
        price_range: Optional[tuple] = None,
        limit: int = 20
    ) -> List[Dict[str, Any]]:
        """
        Discover specific product opportunities.

        Analyzes successful products to identify patterns and opportunities.
        """
        # This would analyze top products across categories
        # For now, return keyword-based opportunities
        opportunities_result = await self.find_opportunities(limit=limit)
        return opportunities_result["opportunities"]

    async def analyze_market_gap(
        self,
        keyword: str,
        existing_products: List[Dict[str, Any]]
    ) -> Dict[str, Any]:
        """
        Analyze a market gap for a specific keyword.

        Identifies what's missing in current product offerings.
        """
        search_analysis = await self.keyword_provider.analyze_search_results(keyword)
        metrics = await self.keyword_provider.get_keyword_metrics(keyword)

        # Analyze existing products
        avg_price = sum(p.get("price", 0) for p in existing_products) / len(existing_products) if existing_products else 0
        avg_rating = sum(p.get("rating", 0) for p in existing_products) / len(existing_products) if existing_products else 0

        # Identify gaps
        gaps = []

        if avg_price > 50:
            gaps.append({
                "type": "price",
                "description": "Market lacks affordable options under $50",
                "opportunity": "Create budget-friendly alternative"
            })

        if avg_rating < 4.5:
            gaps.append({
                "type": "quality",
                "description": "Existing products have quality issues",
                "opportunity": "Focus on superior quality and customer service"
            })

        if search_analysis.get("total_results", 0) < 5000:
            gaps.append({
                "type": "supply",
                "description": "Low supply relative to demand",
                "opportunity": "Enter market with diverse product range"
            })

        return {
            "keyword": keyword,
            "market_metrics": metrics,
            "search_analysis": search_analysis,
            "current_offerings": {
                "average_price": round(avg_price, 2),
                "average_rating": round(avg_rating, 1),
                "product_count": len(existing_products),
            },
            "identified_gaps": gaps,
            "recommendation": f"Found {len(gaps)} market gaps to exploit",
        }
