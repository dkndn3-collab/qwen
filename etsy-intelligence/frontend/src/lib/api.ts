// API Client for Etsy Market Intelligence Backend
import type { 
  Shop, Product, Keyword, Opportunity, 
  SearchAnalysis, TrendingKeyword, DashboardStats,
  ApiResponse, ApiError 
} from '@/types';

const API_BASE_URL = process.env.NEXT_PUBLIC_API_URL || 'http://localhost:8000/api';

class ApiClient {
  private baseUrl: string;
  private token: string | null = null;

  constructor(baseUrl: string = API_BASE_URL) {
    this.baseUrl = baseUrl;
  }

  setToken(token: string) {
    this.token = token;
  }

  private async request<T>(endpoint: string, options?: RequestInit): Promise<ApiResponse<T>> {
    const url = `${this.baseUrl}${endpoint}`;
    const headers: HeadersInit = {
      'Content-Type': 'application/json',
      ...(this.token && { Authorization: `Bearer ${this.token}` }),
      ...options?.headers,
    };

    try {
      const response = await fetch(url, {
        ...options,
        headers,
      });

      const data = await response.json();

      if (!response.ok) {
        throw new Error((data as ApiError).error || 'Request failed');
      }

      return data as ApiResponse<T>;
    } catch (error) {
      console.error('API request failed:', error);
      throw error;
    }
  }

  // Shop endpoints
  async analyzeShop(shopUrl: string): Promise<ApiResponse<Shop>> {
    return this.request<Shop>('/shops/analyze', {
      method: 'POST',
      body: JSON.stringify({ url: shopUrl }),
    });
  }

  async getShopProducts(shopName: string): Promise<ApiResponse<Product[]>> {
    return this.request<Product[]>(`/shops/${encodeURIComponent(shopName)}/products`);
  }

  async getShopCompetitors(shopName: string): Promise<ApiResponse<any>> {
    return this.request(`/shops/${encodeURIComponent(shopName)}/competitors`);
  }

  // Keyword endpoints
  async researchKeywords(query: string, filters?: any): Promise<ApiResponse<Keyword[]>> {
    return this.request<Keyword[]>('/keywords/research', {
      method: 'POST',
      body: JSON.stringify({ query, ...filters }),
    });
  }

  async getTrendingKeywords(): Promise<ApiResponse<TrendingKeyword[]>> {
    return this.request<TrendingKeyword[]>('/trends/keywords');
  }

  // Product endpoints
  async analyzeProduct(productUrl: string): Promise<ApiResponse<Product>> {
    return this.request<Product>('/products/analyze', {
      method: 'POST',
      body: JSON.stringify({ url: productUrl }),
    });
  }

  // Search endpoints
  async analyzeSearch(query: string): Promise<ApiResponse<SearchAnalysis>> {
    return this.request<SearchAnalysis>('/search/analyze', {
      method: 'POST',
      body: JSON.stringify({ query }),
    });
  }

  // Opportunity endpoints
  async findOpportunities(filters?: any): Promise<ApiResponse<Opportunity[]>> {
    return this.request<Opportunity[]>('/opportunities', {
      method: 'POST',
      body: JSON.stringify(filters || {}),
    });
  }

  // Dashboard
  async getDashboardStats(): Promise<ApiResponse<DashboardStats>> {
    return this.request<DashboardStats>('/dashboard/stats');
  }

  // Saved searches
  async saveSearch(name: string, query: string, filters?: any): Promise<ApiResponse<any>> {
    return this.request('/saved-searches', {
      method: 'POST',
      body: JSON.stringify({ name, query, filters }),
    });
  }

  async getSavedSearches(): Promise<ApiResponse<any[]>> {
    return this.request<any[]>('/saved-searches');
  }

  // Watchlist
  async addToWatchlist(type: 'shop' | 'product' | 'keyword', entityId: string, name: string): Promise<ApiResponse<any>> {
    return this.request('/watchlist', {
      method: 'POST',
      body: JSON.stringify({ type, entityId, name }),
    });
  }

  async getWatchlist(): Promise<ApiResponse<any[]>> {
    return this.request<any[]>('/watchlist');
  }

  async removeFromWatchlist(id: string): Promise<ApiResponse<void>> {
    return this.request<void>(`/watchlist/${id}`, {
      method: 'DELETE',
    });
  }
}

export const apiClient = new ApiClient();
export default apiClient;
