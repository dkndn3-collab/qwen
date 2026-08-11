"""
Keyword service for keyword research and analysis.

This service handles keyword research, opportunity scoring, and trend analysis.
"""

from typing import Dict, List, Any, Optional
from datetime import datetime

from ..providers.interfaces import KeywordProviderInterface


class KeywordService:
    """Service for keyword-related operations."""

    def __init__(self, keyword_provider: KeywordProviderInterface):
        self.keyword_provider = keyword_provider

    async def research_keywords(self, seed_keywords: List[str], limit: int = 50) -> Dict[str, Any]:
        """
        Research keywords based on seed keywords.

        Args:
            seed_keywords: List of starting keywords to research
            limit: Maximum number of related keywords to return

        Returns:
            Comprehensive keyword research results
        """
        results = []

        for seed in seed_keywords:
            # Get metrics for seed keyword
            seed_metrics = await self.keyword_provider.get_keyword_metrics(seed)
            results.append(seed_metrics)

            # Get related keywords
            related = await self.keyword_provider.get_related_keywords(seed, limit=limit // len(seed_keywords))
            results.extend(related)

        # Calculate opportunity scores
        for keyword_data in results:
            if "opportunity_score" not in keyword_data:
                keyword_data["opportunity_score"] = self._calculate_opportunity_score(
                    keyword_data.get("search_volume", 0),
                    keyword_data.get("competition", 0.5),
                    keyword_data.get("trend", 0),
                )

        # Sort by opportunity score
        results.sort(key=lambda x: x.get("opportunity_score", 0), reverse=True)

        return {
            "seed_keywords": seed_keywords,
            "results": results[:limit],
            "summary": self._generate_summary(results),
            "research_date": datetime.now().isoformat(),
        }

    def _calculate_opportunity_score(
        self,
        search_volume: int,
        competition: float,
        trend: float,
        max_volume: int = 500000
    ) -> float:
        """
        Calculate keyword opportunity score (0-100).

        Formula:
        Score = (Volume Score × 0.4) + ((1 - Competition) × 30) + (Trend Score × 30)

        Higher is better - indicates good opportunities.
        """
        # Normalize search volume (0-40 points)
        volume_score = min(search_volume / max_volume * 40, 40)

        # Competition score - lower competition is better (0-30 points)
        competition_score = (1 - competition) * 30

        # Trend score - positive trend is better (0-30 points)
        # Normalize trend from [-0.5, 0.5] to [0, 30]
        trend_score = min(max((trend + 0.5) * 30, 0), 30)

        total = volume_score + competition_score + trend_score
        return round(min(total, 100), 1)

    def _generate_summary(self, keywords: List[Dict[str, Any]]) -> Dict[str, Any]:
        """Generate summary statistics for keyword research."""
        if not keywords:
            return {"total_keywords": 0}

        volumes = [k.get("search_volume", 0) for k in keywords]
        competitions = [k.get("competition", 0) for k in keywords]
        opportunity_scores = [k.get("opportunity_score", 0) for k in keywords]

        high_opportunities = [k for k in keywords if k.get("opportunity_score", 0) >= 75]
        medium_opportunities = [k for k in keywords if 50 <= k.get("opportunity_score", 0) < 75]
        low_opportunities = [k for k in keywords if k.get("opportunity_score", 0) < 50]

        return {
            "total_keywords": len(keywords),
            "average_search_volume": round(sum(volumes) / len(volumes), 0),
            "average_competition": round(sum(competitions) / len(competitions), 2),
            "average_opportunity_score": round(sum(opportunity_scores) / len(opportunity_scores), 1),
            "high_opportunities_count": len(high_opportunities),
            "medium_opportunities_count": len(medium_opportunities),
            "low_opportunities_count": len(low_opportunities),
            "best_keyword": max(keywords, key=lambda x: x.get("opportunity_score", 0))["keyword"] if keywords else None,
        }

    async def get_trending_keywords(self, category: Optional[str] = None, limit: int = 50) -> List[Dict[str, Any]]:
        """Get trending keywords."""
        return await self.keyword_provider.get_trending_keywords(category, limit)

    async def analyze_keyword(self, keyword: str) -> Dict[str, Any]:
        """
        Perform deep analysis on a single keyword.

        Returns comprehensive data including metrics, trends, and recommendations.
        """
        metrics = await self.keyword_provider.get_keyword_metrics(keyword)
        related = await self.keyword_provider.get_related_keywords(keyword, limit=10)
        search_analysis = await self.keyword_provider.analyze_search_results(keyword)

        # Generate recommendations
        recommendations = self._generate_recommendations(metrics, search_analysis)

        return {
            "keyword": keyword,
            "metrics": metrics,
            "related_keywords": related,
            "search_analysis": search_analysis,
            "recommendations": recommendations,
            "analysis_date": datetime.now().isoformat(),
        }

    def _generate_recommendations(
        self,
        metrics: Dict[str, Any],
        search_analysis: Dict[str, Any]
    ) -> List[str]:
        """Generate actionable recommendations based on keyword analysis."""
        recommendations = []

        opportunity_score = metrics.get("opportunity_score", 50)
        competition = metrics.get("competition", 0.5)
        trend = metrics.get("trend", 0)
        search_volume = metrics.get("search_volume", 0)

        if opportunity_score >= 75:
            recommendations.append("✅ High opportunity keyword - prioritize this in your SEO strategy")
        elif opportunity_score >= 50:
            recommendations.append("⚠️ Medium opportunity - consider using in product descriptions")
        else:
            recommendations.append("❌ Low opportunity - may be too competitive or low demand")

        if competition < 0.5:
            recommendations.append("💡 Low competition - easier to rank for this keyword")
        elif competition > 0.8:
            recommendations.append("⚠️ High competition - will need strong SEO to rank")

        if trend > 0.2:
            recommendations.append("📈 Strong upward trend - growing demand")
        elif trend < -0.1:
            recommendations.append("📉 Declining trend - demand may be decreasing")

        if search_volume > 100000:
            recommendations.append("🎯 High search volume - significant traffic potential")
        elif search_volume < 5000:
            recommendations.append("💎 Low search volume - niche keyword, less competition")

        return recommendations

    async def find_keyword_gaps(
        self,
        shop_keywords: List[str],
        competitor_keywords: List[str],
        limit: int = 20
    ) -> List[Dict[str, Any]]:
        """
        Find keyword gaps - keywords competitors use but the shop doesn't.

        Args:
            shop_keywords: Keywords used by the shop
            competitor_keywords: Keywords used by competitors
            limit: Maximum number of gaps to return

        Returns:
            List of keyword opportunities sorted by opportunity score
        """
        shop_set = set(k.lower() for k in shop_keywords)
        competitor_set = set(k.lower() for k in competitor_keywords)

        # Find gaps
        gaps = competitor_set - shop_set

        # Get metrics for gap keywords
        gap_analysis = []
        for gap_keyword in gaps:
            try:
                metrics = await self.keyword_provider.get_keyword_metrics(gap_keyword)
                gap_analysis.append({
                    "keyword": gap_keyword,
                    "gap_type": "missing",
                    **metrics
                })
            except ValueError:
                continue

        # Sort by opportunity score
        gap_analysis.sort(key=lambda x: x.get("opportunity_score", 0), reverse=True)

        return gap_analysis[:limit]
