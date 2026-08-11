# Etsy Intelligence Frontend

Next.js 14 frontend for Etsy Market Intelligence SaaS.

## Tech Stack

- **Framework:** Next.js 14 (App Router)
- **Language:** TypeScript
- **Styling:** Tailwind CSS 3
- **UI Components:** shadcn/ui inspired
- **Icons:** Lucide React
- **API Client:** Fetch API with type-safe responses

## Getting Started

### Prerequisites

- Node.js 18+ 
- npm or yarn

### Installation

```bash
npm install
```

### Development

```bash
npm run dev
```

Open [http://localhost:3000](http://localhost:3000)

### Build for Production

```bash
npm run build
npm start
```

## Environment Variables

Create a `.env.local` file:

```env
NEXT_PUBLIC_API_URL=http://localhost:8000/api
```

For production on Vercel, set:
- `NEXT_PUBLIC_API_URL` to your backend URL

## Project Structure

```
src/
├── app/              # Next.js App Router pages
│   ├── layout.tsx    # Root layout
│   ├── page.tsx      # Landing page
│   └── globals.css   # Global styles
├── components/       # React components
│   ├── ui/           # Base UI components (button, input, card, badge)
│   ├── ShopAnalyzer.tsx
│   └── KeywordResearch.tsx
├── lib/              # Utilities
│   ├── api.ts        # API client
│   └── utils.ts      # Helper functions
├── hooks/            # Custom hooks
│   └── useApi.ts
└── types/            # TypeScript types
    └── index.ts
```

## Features

- 🏪 **Shop Analyzer** - Analyze Etsy shops for insights
- 🔍 **Keyword Research** - Discover profitable keywords
- 📊 **Opportunity Finder** - Find market opportunities
- 📈 **Market Trends** - Track trending keywords

## Deployment on Vercel

### Option 1: Vercel Dashboard

1. Push code to GitHub
2. Go to [vercel.com](https://vercel.com)
3. Import your repository
4. Set environment variables:
   - `NEXT_PUBLIC_API_URL` = Your backend URL
5. Deploy

### Option 2: Vercel CLI

```bash
npm i -g vercel
vercel login
vercel --prod
```

### Post-Deployment

1. Update `NEXT_PUBLIC_API_URL` in Vercel dashboard
2. Redeploy if needed
3. Add custom domain (optional)

## API Integration

The frontend connects to the FastAPI backend:

```typescript
import apiClient from '@/lib/api';

// Analyze a shop
const result = await apiClient.analyzeShop('https://etsy.com/shop/Example');

// Research keywords
const keywords = await apiClient.researchKeywords('handmade jewelry');
```

## Component Library

Base components are in `src/components/ui/`:

- `Button` - Multiple variants (default, outline, ghost, etc.)
- `Input` - Form input with Tailwind styling
- `Card` - Card container with header, title, content
- `Badge` - Label badges with variants

All components support dark mode via CSS variables.

## Styling System

Uses CSS variables for theming (shadcn/ui style):

```css
:root {
  --background: 0 0% 100%;
  --foreground: 240 10% 3.9%;
  --primary: 240 5.9% 10%;
  /* ... more variables */
}
```

Toggle dark mode by adding `.dark` class to html element.

## License

MIT
