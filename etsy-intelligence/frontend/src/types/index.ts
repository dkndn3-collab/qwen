// Etsy Market Intelligence - TypeScript Types

export interface Shop {
  id: string;
  name: string;
  url: string;
  description?: string;
  logo?: string;
  banner?: string;
  location?: string;
  establishedDate?: string;
  totalSales?: number;
  totalProducts?: number;
  averagePrice?: number;
  rating?: number;
  reviewCount?: number;
  followers?: number;
  categories?: string[];
  topKeywords?: string[];
  estimatedMonthlyRevenue?: number;
  growthRate?: number;
  lastAnalyzed?: string;
}

export interface ShopMetrics {
  totalProducts: number;
  totalSales: number;
  averagePrice: number;
  estimatedMonthlyRevenue: number;
  growthRate: number;
  conversionRate?: number;
  topCategories: CategoryBreakdown[];
}

export interface CategoryBreakdown {
  category: string;
  count: number;
  percentage: number;
  revenue?: number;
}

export interface Product {
  id: string;
  shopId: string;
  title: string;
  description?: string;
  price: number;
  currency: string;
  images?: string[];
  url: string;
  category?: string;
  tags?: string[];
  views?: number;
  favorites?: number;
  sales?: number;
  estimatedRevenue?: number;
  seoScore?: number;
  lastAnalyzed?: string;
}

export interface Keyword {
  id: string;
  term: string;
  searchVolume: number;
  competition: 'low' | 'medium' | 'high';
  competitionScore: number;
  trend: number;
  cpc?: number;
  opportunityScore: number;
  relatedKeywords?: string[];
  categories?: string[];
  seasonalTrend?: boolean;
}

export interface KeywordResearchResult {
  keyword: string;
  searchVolume: number;
  competition: 'low' | 'medium' | 'high';
  competitionScore: number;
  trend: number;
  opportunityScore: number;
  relatedKeywords: RelatedKeyword[];
  trendData?: TrendPoint[];
}

export interface RelatedKeyword {
  term: string;
  searchVolume: number;
  competitionScore: number;
  relevanceScore: number;
}

export interface TrendPoint {
  date: string;
  value: number;
}

export interface Opportunity {
  id: string;
  keyword: string;
  category?: string;
  searchVolume: number;
  competition: 'low' | 'medium' | 'high';
  opportunityScore: number;
  opportunityLevel: 'high' | 'medium' | 'low';
  estimatedRevenue: number;
  clickPotential: number;
  trendDirection: 'up' | 'stable' | 'down';
  recommendations: string[];
}

export interface Competitor {
  shopId: string;
  shopName: string;
  similarityScore: number;
  commonKeywords: string[];
  overlappingProducts: number;
  priceRange: {
    min: number;
    max: number;
  };
  strengths: string[];
  weaknesses: string[];
}

export interface SearchAnalysis {
  query: string;
  totalResults: number;
  averagePrice: number;
  priceRange: {
    min: number;
    max: number;
  };
  topShops: Shop[];
  topProducts: Product[];
  commonTags: string[];
  saturationLevel: 'low' | 'medium' | 'high';
  opportunityScore: number;
}

export interface TrendingKeyword {
  term: string;
  growthRate: number;
  searchVolume: number;
  category?: string;
  seasonalFactor?: number;
}

export interface DashboardStats {
  trackedShops: number;
  trackedProducts: number;
  savedKeywords: number;
  totalAnalyses: number;
  highOpportunities: number;
  trendingKeywords: TrendingKeyword[];
}

export interface SavedSearch {
  id: string;
  name: string;
  query: string;
  filters?: Record<string, any>;
  createdAt: string;
  updatedAt: string;
}

export interface WatchlistItem {
  id: string;
  type: 'shop' | 'product' | 'keyword';
  entityId: string;
  name: string;
  notes?: string;
  alertsEnabled: boolean;
  createdAt: string;
}

export interface AnalysisJob {
  id: string;
  type: 'shop' | 'keyword' | 'product' | 'search';
  status: 'pending' | 'processing' | 'completed' | 'failed';
  progress: number;
  result?: any;
  error?: string;
  createdAt: string;
  completedAt?: string;
}

export interface ApiResponse<T> {
  data: T;
  success: boolean;
  message?: string;
  timestamp: string;
}

export interface ApiError {
  success: false;
  error: string;
  code?: string;
  details?: any;
}
