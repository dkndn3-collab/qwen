"""
Mock providers for development and testing.

These providers return realistic mock data without requiring API credentials.
"""

import random
from datetime import datetime, timedelta
from typing import Dict, List, Any, Optional

from .interfaces import EtsyProviderInterface, KeywordProviderInterface


class MockEtsyProvider(EtsyProviderInterface):
    """Mock Etsy provider for development."""

    def __init__(self):
        self._shops = self._generate_mock_shops()
        self._products = self._generate_mock_products()

    def _generate_mock_shops(self) -> Dict[str, Dict[str, Any]]:
        """Generate mock shop data."""
        return {
            "handmadehaven": {
                "shop_id": "12345678",
                "shop_name": "HandmadeHaven",
                "title": "Handmade Jewelry & Accessories",
                "description": "Unique handmade jewelry crafted with love. Each piece is one-of-a-kind.",
                "logo_url": "https://example.com/logo1.jpg",
                "banner_url": "https://example.com/banner1.jpg",
                "location": "Portland, Oregon",
                "created_date": (datetime.now() - timedelta(days=730)).isoformat(),
                "metrics": {
                    "total_sales": 15420,
                    "total_reviews": 3251,
                    "average_rating": 4.8,
                    "total_products": 287,
                    "followers": 8934,
                    "monthly_visitors": 45000,
                    "conversion_rate": 3.2,
                },
                "categories": ["Jewelry", "Accessories", "Gifts"],
                "top_keywords": ["handmade jewelry", "silver necklace", "boho earrings"],
            },
            "vintagefinds": {
                "shop_id": "23456789",
                "shop_name": "VintageFinds",
                "title": "Vintage Home Decor & Collectibles",
                "description": "Curated vintage items from the 1950s-1980s. Authentic pieces with history.",
                "logo_url": "https://example.com/logo2.jpg",
                "banner_url": "https://example.com/banner2.jpg",
                "location": "Brooklyn, New York",
                "created_date": (datetime.now() - timedelta(days=1095)).isoformat(),
                "metrics": {
                    "total_sales": 8750,
                    "total_reviews": 1892,
                    "average_rating": 4.7,
                    "total_products": 412,
                    "followers": 5621,
                    "monthly_visitors": 32000,
                    "conversion_rate": 2.8,
                },
                "categories": ["Home Decor", "Vintage", "Collectibles"],
                "top_keywords": ["vintage decor", "mid century", "retro kitchen"],
            },
            "craftycorner": {
                "shop_id": "34567890",
                "shop_name": "CraftyCorner",
                "title": "DIY Craft Supplies & Kits",
                "description": "Everything you need for your next crafting project. Quality supplies at great prices.",
                "logo_url": "https://example.com/logo3.jpg",
                "banner_url": "https://example.com/banner3.jpg",
                "location": "Austin, Texas",
                "created_date": (datetime.now() - timedelta(days=545)).isoformat(),
                "metrics": {
                    "total_sales": 22100,
                    "total_reviews": 4567,
                    "average_rating": 4.9,
                    "total_products": 856,
                    "followers": 12453,
                    "monthly_visitors": 67000,
                    "conversion_rate": 4.1,
                },
                "categories": ["Craft Supplies", "DIY Kits", "Tools"],
                "top_keywords": ["craft supplies", "diy kit", "scrapbooking"],
            },
        }

    def _generate_mock_products(self) -> List[Dict[str, Any]]:
        """Generate mock product data."""
        base_products = [
            {
                "product_id": "prod_001",
                "shop_name": "handmadehaven",
                "title": "Sterling Silver Moon Phase Necklace",
                "description": "Beautiful handmade sterling silver necklace featuring moon phases.",
                "price": 45.99,
                "currency": "USD",
                "images": ["https://example.com/product1_1.jpg", "https://example.com/product1_2.jpg"],
                "category": "Jewelry",
                "tags": ["silver", "moon", "necklace", "handmade", "boho"],
                "metrics": {
                    "views": 15420,
                    "favorites": 892,
                    "sales": 342,
                    "revenue": 15729.58,
                    "conversion_rate": 2.2,
                },
                "seo_score": 87,
                "created_date": (datetime.now() - timedelta(days=180)).isoformat(),
            },
            {
                "product_id": "prod_002",
                "shop_name": "handmadehaven",
                "title": "Bohemian Turquoise Drop Earrings",
                "description": "Handcrafted turquoise earrings with antique silver findings.",
                "price": 32.50,
                "currency": "USD",
                "images": ["https://example.com/product2_1.jpg"],
                "category": "Jewelry",
                "tags": ["turquoise", "earrings", "boho", "silver", "handmade"],
                "metrics": {
                    "views": 8934,
                    "favorites": 521,
                    "sales": 198,
                    "revenue": 6435.00,
                    "conversion_rate": 2.2,
                },
                "seo_score": 82,
                "created_date": (datetime.now() - timedelta(days=120)).isoformat(),
            },
            {
                "product_id": "prod_003",
                "shop_name": "vintagefinds",
                "title": "Mid Century Modern Ceramic Vase",
                "description": "Authentic 1960s ceramic vase in excellent condition.",
                "price": 85.00,
                "currency": "USD",
                "images": ["https://example.com/product3_1.jpg"],
                "category": "Home Decor",
                "tags": ["vintage", "ceramic", "mid century", "vase", "1960s"],
                "metrics": {
                    "views": 5621,
                    "favorites": 312,
                    "sales": 87,
                    "revenue": 7395.00,
                    "conversion_rate": 1.5,
                },
                "seo_score": 79,
                "created_date": (datetime.now() - timedelta(days=90)).isoformat(),
            },
            {
                "product_id": "prod_004",
                "shop_name": "craftycorner",
                "title": "Complete Scrapbooking Starter Kit",
                "description": "Everything you need to start scrapbooking. Includes papers, stickers, and tools.",
                "price": 49.99,
                "currency": "USD",
                "images": ["https://example.com/product4_1.jpg"],
                "category": "Craft Supplies",
                "tags": ["scrapbooking", "kit", "diy", "craft", "starter"],
                "metrics": {
                    "views": 12453,
                    "favorites": 734,
                    "sales": 456,
                    "revenue": 22795.44,
                    "conversion_rate": 3.7,
                },
                "seo_score": 91,
                "created_date": (datetime.now() - timedelta(days=60)).isoformat(),
            },
        ]
        return base_products

    async def get_shop_info(self, shop_name: str) -> Dict[str, Any]:
        """Get basic shop information."""
        shop = self._shops.get(shop_name.lower())
        if not shop:
            raise ValueError(f"Shop '{shop_name}' not found")
        return shop

    async def get_shop_products(self, shop_name: str, limit: int = 50) -> List[Dict[str, Any]]:
        """Get products from a shop."""
        products = [p for p in self._products if p["shop_name"] == shop_name.lower()]
        return products[:limit]

    async def get_product_details(self, product_id: str) -> Dict[str, Any]:
        """Get detailed product information."""
        for product in self._products:
            if product["product_id"] == product_id:
                return product
        raise ValueError(f"Product '{product_id}' not found")

    async def search_shops(self, query: str, limit: int = 10) -> List[Dict[str, Any]]:
        """Search for shops by query."""
        results = []
        query_lower = query.lower()
        for shop in self._shops.values():
            if (query_lower in shop["shop_name"].lower() or
                query_lower in shop["title"].lower() or
                query_lower in shop["description"].lower()):
                results.append(shop)
        return results[:limit]

    async def get_competitors(self, shop_name: str, limit: int = 5) -> List[Dict[str, Any]]:
        """Find competing shops."""
        shop = self._shops.get(shop_name.lower())
        if not shop:
            raise ValueError(f"Shop '{shop_name}' not found")

        competitors = []
        for name, other_shop in self._shops.items():
            if name != shop_name.lower():
                # Check for category overlap
                common_categories = set(shop["categories"]) & set(other_shop["categories"])
                if common_categories:
                    competitors.append({
                        **other_shop,
                        "common_categories": list(common_categories),
                        "competition_score": len(common_categories) / len(shop["categories"]),
                    })

        return sorted(competitors, key=lambda x: x["competition_score"], reverse=True)[:limit]


class MockKeywordProvider(KeywordProviderInterface):
    """Mock keyword provider for development."""

    def __init__(self):
        self._keywords = self._generate_mock_keywords()

    def _generate_mock_keywords(self) -> Dict[str, Dict[str, Any]]:
        """Generate mock keyword data."""
        return {
            "handmade jewelry": {
                "keyword": "handmade jewelry",
                "search_volume": 245000,
                "competition": 0.72,
                "trend": 0.15,
                "cpc": 1.25,
                "seasonality": "high_q4",
                "related_keywords": ["custom jewelry", "artisan jewelry", "unique jewelry"],
                "opportunity_score": 68,
            },
            "silver necklace": {
                "keyword": "silver necklace",
                "search_volume": 165000,
                "competition": 0.65,
                "trend": 0.08,
                "cpc": 1.10,
                "seasonality": "steady",
                "related_keywords": ["sterling silver necklace", "silver chain", "pendant necklace"],
                "opportunity_score": 72,
            },
            "boho earrings": {
                "keyword": "boho earrings",
                "search_volume": 89000,
                "competition": 0.58,
                "trend": 0.22,
                "cpc": 0.95,
                "seasonality": "high_spring_summer",
                "related_keywords": ["bohemian earrings", "dangle earrings", "statement earrings"],
                "opportunity_score": 78,
            },
            "vintage decor": {
                "keyword": "vintage decor",
                "search_volume": 198000,
                "competition": 0.68,
                "trend": 0.12,
                "cpc": 1.35,
                "seasonality": "high_q4",
                "related_keywords": ["retro decor", "antique decor", "mid century decor"],
                "opportunity_score": 71,
            },
            "craft supplies": {
                "keyword": "craft supplies",
                "search_volume": 312000,
                "competition": 0.75,
                "trend": 0.05,
                "cpc": 1.45,
                "seasonality": "high_q4",
                "related_keywords": ["diy supplies", "crafting materials", "art supplies"],
                "opportunity_score": 65,
            },
            "personalized gift": {
                "keyword": "personalized gift",
                "search_volume": 421000,
                "competition": 0.82,
                "trend": 0.35,
                "cpc": 1.85,
                "seasonality": "very_high_q4",
                "related_keywords": ["custom gift", "engraved gift", "monogram gift"],
                "opportunity_score": 82,
            },
        }

    async def get_keyword_metrics(self, keyword: str) -> Dict[str, Any]:
        """Get search volume, competition, and trend data for a keyword."""
        keyword_lower = keyword.lower()
        if keyword_lower in self._keywords:
            return self._keywords[keyword_lower]

        # Generate synthetic data for unknown keywords
        return {
            "keyword": keyword_lower,
            "search_volume": random.randint(1000, 100000),
            "competition": round(random.uniform(0.3, 0.9), 2),
            "trend": round(random.uniform(-0.2, 0.4), 2),
            "cpc": round(random.uniform(0.5, 2.5), 2),
            "seasonality": "steady",
            "related_keywords": [],
            "opportunity_score": random.randint(40, 85),
        }

    async def get_related_keywords(self, keyword: str, limit: int = 20) -> List[Dict[str, Any]]:
        """Get related keyword suggestions."""
        keyword_lower = keyword.lower()
        if keyword_lower in self._keywords:
            related = self._keywords[keyword_lower]["related_keywords"]
            return [
                {
                    "keyword": kw,
                    "search_volume": random.randint(5000, 50000),
                    "competition": round(random.uniform(0.4, 0.8), 2),
                    "opportunity_score": random.randint(50, 90),
                }
                for kw in related[:limit]
            ]

        # Generate synthetic related keywords
        base_words = ["custom", "unique", "handmade", "artisan", "personalized"]
        return [
            {
                "keyword": f"{word} {keyword_lower}",
                "search_volume": random.randint(5000, 50000),
                "competition": round(random.uniform(0.4, 0.8), 2),
                "opportunity_score": random.randint(50, 90),
            }
            for word in base_words[:limit]
        ]

    async def get_trending_keywords(self, category: Optional[str] = None, limit: int = 50) -> List[Dict[str, Any]]:
        """Get trending keywords overall or in a category."""
        trending = [
            {"keyword": "personalized gift", "trend": 0.35, "search_volume": 421000},
            {"keyword": "boho earrings", "trend": 0.22, "search_volume": 89000},
            {"keyword": "handmade jewelry", "trend": 0.15, "search_volume": 245000},
            {"keyword": "vintage decor", "trend": 0.12, "search_volume": 198000},
            {"keyword": "silver necklace", "trend": 0.08, "search_volume": 165000},
        ]
        return trending[:limit]

    async def analyze_search_results(self, keyword: str, limit: int = 20) -> Dict[str, Any]:
        """Analyze search results for a keyword."""
        metrics = await self.get_keyword_metrics(keyword)
        return {
            "keyword": keyword,
            "total_results": random.randint(1000, 50000),
            "average_price": round(random.uniform(15, 85), 2),
            "average_rating": round(random.uniform(4.2, 4.9), 1),
            "top_competitors": ["shop1", "shop2", "shop3"],
            "market_metrics": metrics,
            "opportunity_level": "high" if metrics["opportunity_score"] >= 75 else "medium" if metrics["opportunity_score"] >= 50 else "low",
        }
