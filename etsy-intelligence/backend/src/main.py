"""
FastAPI application for Etsy Market Intelligence SaaS.
"""

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from typing import Dict, Any

from src.providers.mock_provider import MockEtsyProvider, MockKeywordProvider
from src.services.shop_service import ShopService
from src.services.keyword_service import KeywordService
from src.services.opportunity_service import OpportunityService

# Initialize providers
etsy_provider = MockEtsyProvider()
keyword_provider = MockKeywordProvider()

# Initialize services
shop_service = ShopService(etsy_provider, keyword_provider)
keyword_service = KeywordService(keyword_provider)
opportunity_service = OpportunityService(etsy_provider, keyword_provider)

# Create FastAPI app
app = FastAPI(
    title="Etsy Market Intelligence API",
    description="API for Etsy shop analysis, keyword research, and opportunity discovery",
    version="1.0.0"
)

# Configure CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000", "http://localhost:8080"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/")
async def root():
    """Root endpoint."""
    return {
        "message": "Etsy Market Intelligence API",
        "version": "1.0.0",
        "status": "running"
    }


@app.get("/health")
async def health_check():
    """Health check endpoint."""
    return {"status": "healthy"}


@app.post("/api/shops/analyze")
async def analyze_shop(shop_name: str):
    """
    Analyze an Etsy shop.

    Returns comprehensive shop data including metrics, products, competitors, and keywords.
    """
    try:
        result = await shop_service.analyze_shop(shop_name)
        return result
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Analysis failed: {str(e)}")


@app.get("/api/shops/{shop_name}/products")
async def get_shop_products(shop_name: str, limit: int = 50):
    """Get products from a shop."""
    try:
        products = await shop_service.get_shop_products(shop_name, limit)
        return {"shop_name": shop_name, "products": products}
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))


@app.get("/api/shops/{shop_name}/competitors")
async def get_competitors(shop_name: str, limit: int = 5):
    """Find competing shops."""
    try:
        competitors = await shop_service.find_competitors(shop_name, limit)
        return {"shop_name": shop_name, "competitors": competitors}
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))


@app.get("/api/shops/{shop_name}/keywords")
async def get_shop_keywords(shop_name: str):
    """Extract and analyze keywords from a shop."""
    try:
        keywords = await shop_service.extract_shop_keywords(shop_name)
        return {"shop_name": shop_name, "keywords": keywords}
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))


@app.post("/api/keywords/research")
async def research_keywords(keywords: list[str], limit: int = 50):
    """Research keywords and find opportunities."""
    try:
        result = await keyword_service.research_keywords(keywords, limit)
        return result
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Research failed: {str(e)}")


@app.get("/api/keywords/trending")
async def get_trending_keywords(category: str = None, limit: int = 50):
    """Get trending keywords."""
    try:
        keywords = await keyword_service.get_trending_keywords(category, limit)
        return {"trending_keywords": keywords}
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to get trends: {str(e)}")


@app.post("/api/keywords/analyze")
async def analyze_keyword(keyword: str):
    """Perform deep analysis on a keyword."""
    try:
        result = await keyword_service.analyze_keyword(keyword)
        return result
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Analysis failed: {str(e)}")


@app.post("/api/opportunities")
async def find_opportunities(filters: Dict[str, Any] = None, limit: int = 20):
    """Find market opportunities."""
    try:
        result = await opportunity_service.find_opportunities(filters, limit)
        return result
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Opportunity search failed: {str(e)}")


@app.post("/api/products/analyze")
async def analyze_product(product_id: str):
    """Analyze a specific product."""
    try:
        product = await etsy_provider.get_product_details(product_id)
        return {"product": product}
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))


@app.get("/api/trends/keywords")
async def get_trend_keywords():
    """Get trending keywords for dashboard."""
    try:
        keywords = await keyword_service.get_trending_keywords(limit=10)
        return keywords
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
