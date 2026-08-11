# Etsy Market Intelligence SaaS

Production-ready Etsy market intelligence and keyword research platform.

## 🎯 Features

- **Shop Analyzer** - Analyze Etsy shops, get metrics, products, and competitors
- **Keyword Research** - Discover high-opportunity keywords with search volume and competition data
- **Opportunity Discovery** - Find market gaps and product opportunities
- **Trend Analysis** - Track trending keywords and emerging markets
- **Product Analysis** - Deep dive into individual product performance

## 🏗️ Architecture

```
etsy-intelligence/
├── backend/          # FastAPI + Python
│   ├── src/
│   │   ├── providers/    # Data provider abstraction
│   │   ├── services/     # Business logic
│   │   └── main.py       # FastAPI application
│   └── requirements.txt
└── frontend/         # Next.js + TypeScript (coming soon)
```

## 🚀 Quick Start

### Backend Setup

```bash
cd backend

# Install dependencies
pip install -r requirements.txt

# Run the server
uvicorn src.main:app --reload --host 0.0.0.0 --port 8000
```

### API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/api/shops/analyze` | Analyze an Etsy shop |
| GET | `/api/shops/{name}/products` | Get shop products |
| GET | `/api/shops/{name}/competitors` | Find competitors |
| POST | `/api/keywords/research` | Research keywords |
| GET | `/api/keywords/trending` | Get trending keywords |
| POST | `/api/opportunities` | Find opportunities |

### Example Usage

```bash
# Analyze a shop
curl -X POST "http://localhost:8000/api/shops/analyze?shop_name=handmadehaven"

# Research keywords
curl -X POST "http://localhost:8000/api/keywords/research" \
  -H "Content-Type: application/json" \
  -d '["handmade jewelry", "boho earrings"]'

# Find opportunities
curl -X POST "http://localhost:8000/api/opportunities" \
  -H "Content-Type: application/json" \
  -d '{"limit": 10}'
```

## 📦 Provider System

The application uses a provider abstraction layer for data sources:

- **Mock Providers** - Development and testing with realistic mock data
- **Etsy API Provider** - Production integration (coming in Phase 2)
- **Scraper Provider** - Fallback option (optional)

Switch providers easily without changing business logic.

## 🔧 Services

- **ShopService** - Shop analysis, metrics, competitor discovery
- **KeywordService** - Keyword research, opportunity scoring
- **OpportunityService** - Market gap analysis, recommendations

## 📊 Opportunity Score Algorithm

```
Score = (SearchDemand × 0.3 + 
         Trend × 0.2 + 
         RevenuePotential × 0.3 + 
         ClickPotential × 0.2) × CompetitionMultiplier

Levels:
- High: 75+
- Medium: 50-74
- Low: <50
```

## 🛠️ Tech Stack

**Backend:**
- FastAPI (Python 3.11+)
- Pydantic (data validation)
- Prisma ORM (database)
- PostgreSQL (database)
- Redis (caching)

**Frontend (coming):**
- Next.js 14
- TypeScript
- Tailwind CSS
- shadcn/ui

## 📝 Development Roadmap

- [x] Phase 1: MVP Foundation (Mock data, core services, API)
- [ ] Phase 2: Real Data Integration (Etsy API, data pipeline)
- [ ] Phase 3: Advanced Features (AI analyst, trends, billing)
- [ ] Phase 4: Scale & Polish (Deployment, security, docs)

## 📄 License

MIT
