'use client';

import { Button } from './ui/button';
import { Input } from './ui/input';
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from './ui/card';
import { Badge } from './ui/badge';
import { Loader2, Search, TrendingUp, TrendingDown, Minus, Download } from 'lucide-react';
import { useState } from 'react';
import apiClient from '@/lib/api';
import type { Keyword } from '@/types';

interface KeywordFilters {
  minVolume?: number;
  maxCompetition?: number;
  category?: string;
}

export default function KeywordResearch() {
  const [query, setQuery] = useState('');
  const [loading, setLoading] = useState(false);
  const [results, setResults] = useState<Keyword[]>([]);
  const [error, setError] = useState<string | null>(null);
  const [filters, setFilters] = useState<KeywordFilters>({});

  const handleSearch = async () => {
    if (!query.trim()) return;

    setLoading(true);
    setError(null);

    try {
      const response = await apiClient.researchKeywords(query, filters);
      setResults(response.data);
    } catch (err) {
      setError(err instanceof Error ? err.message : 'Search failed');
    } finally {
      setLoading(false);
    }
  };

  const getOpportunityColor = (score: number) => {
    if (score >= 75) return 'bg-green-100 text-green-800';
    if (score >= 50) return 'bg-yellow-100 text-yellow-800';
    return 'bg-red-100 text-red-800';
  };

  const getCompetitionBadge = (competition: string) => {
    const variants = {
      low: 'bg-green-100 text-green-800',
      medium: 'bg-yellow-100 text-yellow-800',
      high: 'bg-red-100 text-red-800',
    };
    return variants[competition as keyof typeof variants] || variants.medium;
  };

  const exportToCSV = () => {
    const headers = ['Keyword', 'Search Volume', 'Competition', 'Score', 'Trend'];
    const rows = results.map(k => 
      [k.term, k.searchVolume, k.competition, k.opportunityScore, k.trend].join(',')
    );
    const csv = [headers.join(','), ...rows].join('\n');
    const blob = new Blob([csv], { type: 'text/csv' });
    const url = URL.createObjectURL(blob);
    const a = document.createElement('a');
    a.href = url;
    a.download = `keywords-${query.replace(/\s+/g, '-')}.csv`;
    a.click();
  };

  return (
    <div className="space-y-6">
      <Card>
        <CardHeader>
          <CardTitle className="flex items-center gap-2">
            <Search className="h-5 w-5" />
            Keyword Research
          </CardTitle>
          <CardDescription>
            Discover high-opportunity keywords for your Etsy products
          </CardDescription>
        </CardHeader>
        <CardContent className="space-y-4">
          <div className="flex gap-2">
            <Input
              placeholder="Enter a keyword (e.g., handmade jewelry)"
              value={query}
              onChange={(e) => setQuery(e.target.value)}
              onKeyDown={(e) => e.key === 'Enter' && handleSearch()}
              disabled={loading}
              className="flex-1"
            />
            <Button onClick={handleSearch} disabled={loading || !query.trim()}>
              {loading ? (
                <>
                  <Loader2 className="mr-2 h-4 w-4 animate-spin" />
                  Searching
                </>
              ) : (
                'Search'
              )}
            </Button>
            {results.length > 0 && (
              <Button variant="outline" onClick={exportToCSV}>
                <Download className="mr-2 h-4 w-4" />
                Export
              </Button>
            )}
          </div>

          <div className="grid gap-4 md:grid-cols-3">
            <Input
              type="number"
              placeholder="Min volume"
              value={filters.minVolume || ''}
              onChange={(e) => setFilters({ ...filters, minVolume: Number(e.target.value) })}
              disabled={loading}
            />
            <Input
              type="number"
              placeholder="Max competition (0-1)"
              value={filters.maxCompetition || ''}
              onChange={(e) => setFilters({ ...filters, maxCompetition: Number(e.target.value) })}
              disabled={loading}
            />
            <Input
              placeholder="Category"
              value={filters.category || ''}
              onChange={(e) => setFilters({ ...filters, category: e.target.value })}
              disabled={loading}
            />
          </div>

          {error && (
            <p className="text-sm text-red-600">{error}</p>
          )}
        </CardContent>
      </Card>

      {results.length > 0 && (
        <Card>
          <CardHeader>
            <CardTitle>Results ({results.length} keywords)</CardTitle>
          </CardHeader>
          <CardContent>
            <div className="rounded-md border">
              <table className="w-full text-sm">
                <thead>
                  <tr className="border-b bg-muted/50">
                    <th className="p-3 text-left font-medium">Keyword</th>
                    <th className="p-3 text-right font-medium">Volume</th>
                    <th className="p-3 text-center font-medium">Competition</th>
                    <th className="p-3 text-right font-medium">Trend</th>
                    <th className="p-3 text-right font-medium">Score</th>
                  </tr>
                </thead>
                <tbody>
                  {results.map((keyword) => (
                    <tr key={keyword.id} className="border-b last:border-0 hover:bg-muted/50">
                      <td className="p-3 font-medium">{keyword.term}</td>
                      <td className="p-3 text-right">{keyword.searchVolume.toLocaleString()}</td>
                      <td className="p-3 text-center">
                        <Badge className={getCompetitionBadge(keyword.competition)}>
                          {keyword.competition}
                        </Badge>
                      </td>
                      <td className="p-3 text-right">
                        <div className="flex items-center justify-end gap-1">
                          {keyword.trend > 0 ? (
                            <TrendingUp className="h-4 w-4 text-green-600" />
                          ) : keyword.trend < 0 ? (
                            <TrendingDown className="h-4 w-4 text-red-600" />
                          ) : (
                            <Minus className="h-4 w-4 text-gray-400" />
                          )}
                          <span className={keyword.trend > 0 ? 'text-green-600' : keyword.trend < 0 ? 'text-red-600' : ''}>
                            {keyword.trend > 0 ? '+' : ''}{keyword.trend}%
                          </span>
                        </div>
                      </td>
                      <td className="p-3 text-right">
                        <Badge className={getOpportunityColor(keyword.opportunityScore)}>
                          {keyword.opportunityScore}
                        </Badge>
                      </td>
                    </tr>
                  ))}
                </tbody>
              </table>
            </div>
          </CardContent>
        </Card>
      )}
    </div>
  );
}
