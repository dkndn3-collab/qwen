'use client';

import { Button } from './ui/button';
import { Input } from './ui/input';
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from './ui/card';
import { Badge } from './ui/badge';
import { Loader2, Search, Store, TrendingUp, DollarSign, Package } from 'lucide-react';
import { useState } from 'react';
import apiClient from '@/lib/api';
import type { Shop } from '@/types';

export default function ShopAnalyzer() {
  const [shopUrl, setShopUrl] = useState('');
  const [loading, setLoading] = useState(false);
  const [result, setResult] = useState<Shop | null>(null);
  const [error, setError] = useState<string | null>(null);

  const handleAnalyze = async () => {
    if (!shopUrl.trim()) return;

    setLoading(true);
    setError(null);

    try {
      const response = await apiClient.analyzeShop(shopUrl);
      setResult(response.data);
    } catch (err) {
      setError(err instanceof Error ? err.message : 'Analysis failed');
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="space-y-6">
      <Card>
        <CardHeader>
          <CardTitle className="flex items-center gap-2">
            <Store className="h-5 w-5" />
            Shop Analyzer
          </CardTitle>
          <CardDescription>
            Analyze any Etsy shop to get insights on performance, products, and opportunities
          </CardDescription>
        </CardHeader>
        <CardContent>
          <div className="flex gap-2">
            <Input
              placeholder="Enter Etsy shop URL (e.g., https://www.etsy.com/shop/ExampleShop)"
              value={shopUrl}
              onChange={(e) => setShopUrl(e.target.value)}
              onKeyDown={(e) => e.key === 'Enter' && handleAnalyze()}
              disabled={loading}
              className="flex-1"
            />
            <Button onClick={handleAnalyze} disabled={loading || !shopUrl.trim()}>
              {loading ? (
                <>
                  <Loader2 className="mr-2 h-4 w-4 animate-spin" />
                  Analyzing
                </>
              ) : (
                <>
                  <Search className="mr-2 h-4 w-4" />
                  Analyze
                </>
              )}
            </Button>
          </div>
          {error && (
            <p className="mt-2 text-sm text-red-600">{error}</p>
          )}
        </CardContent>
      </Card>

      {result && (
        <div className="grid gap-4 md:grid-cols-2 lg:grid-cols-4">
          <Card>
            <CardHeader className="pb-2">
              <CardDescription>Total Products</CardDescription>
              <CardTitle className="text-3xl">{result.totalProducts?.toLocaleString()}</CardTitle>
            </CardHeader>
            <CardContent>
              <div className="flex items-center text-sm text-green-600">
                <Package className="mr-1 h-4 w-4" />
                Active listings
              </div>
            </CardContent>
          </Card>

          <Card>
            <CardHeader className="pb-2">
              <CardDescription>Est. Monthly Revenue</CardDescription>
              <CardTitle className="text-3xl">${result.estimatedMonthlyRevenue?.toLocaleString()}</CardTitle>
            </CardHeader>
            <CardContent>
              <div className="flex items-center text-sm text-green-600">
                <DollarSign className="mr-1 h-4 w-4" />
                Based on sales data
              </div>
            </CardContent>
          </Card>

          <Card>
            <CardHeader className="pb-2">
              <CardDescription>Average Price</CardDescription>
              <CardTitle className="text-3xl">${result.averagePrice?.toFixed(2)}</CardTitle>
            </CardHeader>
            <CardContent>
              <div className="flex items-center text-sm text-muted-foreground">
                Per product
              </div>
            </CardContent>
          </Card>

          <Card>
            <CardHeader className="pb-2">
              <CardDescription>Growth Rate</CardDescription>
              <CardTitle className="text-3xl">{result.growthRate?.toFixed(1)}%</CardTitle>
            </CardHeader>
            <CardContent>
              <div className="flex items-center text-sm text-green-600">
                <TrendingUp className="mr-1 h-4 w-4" />
                Last 30 days
              </div>
            </CardContent>
          </Card>
        </div>
      )}

      {result && (
        <Card>
          <CardHeader>
            <CardTitle>Shop Details</CardTitle>
          </CardHeader>
          <CardContent className="space-y-4">
            <div className="grid gap-4 md:grid-cols-2">
              <div>
                <h4 className="font-medium mb-2">Basic Info</h4>
                <dl className="space-y-2 text-sm">
                  <div className="flex justify-between">
                    <dt className="text-muted-foreground">Shop Name</dt>
                    <dd className="font-medium">{result.name}</dd>
                  </div>
                  {result.location && (
                    <div className="flex justify-between">
                      <dt className="text-muted-foreground">Location</dt>
                      <dd className="font-medium">{result.location}</dd>
                    </div>
                  )}
                  {result.establishedDate && (
                    <div className="flex justify-between">
                      <dt className="text-muted-foreground">Established</dt>
                      <dd className="font-medium">{result.establishedDate}</dd>
                    </div>
                  )}
                  {result.rating && (
                    <div className="flex justify-between">
                      <dt className="text-muted-foreground">Rating</dt>
                      <dd className="font-medium">{result.rating} ⭐ ({result.reviewCount?.toLocaleString()} reviews)</dd>
                    </div>
                  )}
                </dl>
              </div>

              <div>
                <h4 className="font-medium mb-2">Categories</h4>
                <div className="flex flex-wrap gap-2">
                  {result.categories?.map((category) => (
                    <Badge key={category} variant="secondary">
                      {category}
                    </Badge>
                  ))}
                </div>

                <h4 className="font-medium mb-2 mt-4">Top Keywords</h4>
                <div className="flex flex-wrap gap-2">
                  {result.topKeywords?.map((keyword) => (
                    <Badge key={keyword} variant="outline">
                      #{keyword}
                    </Badge>
                  ))}
                </div>
              </div>
            </div>

            {result.description && (
              <div>
                <h4 className="font-medium mb-2">Description</h4>
                <p className="text-sm text-muted-foreground">{result.description}</p>
              </div>
            )}
          </CardContent>
        </Card>
      )}
    </div>
  );
}
