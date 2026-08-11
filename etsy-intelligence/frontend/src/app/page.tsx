import Link from "next/link";
import { Store, Search, TrendingUp, BarChart3 } from "lucide-react";

export default function Home() {
  return (
    <div className="min-h-screen bg-gradient-to-b from-background to-muted">
      {/* Header */}
      <header className="border-b bg-background/95 backdrop-blur supports-[backdrop-filter]:bg-background/60">
        <div className="container flex h-16 items-center justify-between">
          <div className="flex items-center gap-2">
            <Store className="h-6 w-6" />
            <span className="text-xl font-bold">Etsy Intelligence</span>
          </div>
          <nav className="hidden md:flex items-center gap-6">
            <Link href="#features" className="text-sm font-medium text-muted-foreground hover:text-foreground">
              Features
            </Link>
            <Link href="#pricing" className="text-sm font-medium text-muted-foreground hover:text-foreground">
              Pricing
            </Link>
            <Link href="#" className="text-sm font-medium">
              Sign In
            </Link>
          </nav>
        </div>
      </header>

      {/* Hero Section */}
      <section className="container py-24 md:py-32">
        <div className="flex flex-col items-center text-center space-y-8">
          <div className="space-y-4 max-w-3xl">
            <h1 className="text-4xl font-bold tracking-tighter sm:text-5xl md:text-6xl">
              Dominate Etsy with Data-Driven Insights
            </h1>
            <p className="text-xl text-muted-foreground max-w-2xl mx-auto">
              Professional market intelligence for Etsy sellers. Analyze shops, discover keywords, 
              and find profitable opportunities before your competitors.
            </p>
          </div>
          <div className="flex flex-col sm:flex-row gap-4">
            <Link 
              href="/dashboard" 
              className="inline-flex h-12 items-center justify-center rounded-md bg-primary px-8 text-sm font-medium text-primary-foreground shadow transition-colors hover:bg-primary/90"
            >
              Start Free Trial
            </Link>
            <Link 
              href="#features" 
              className="inline-flex h-12 items-center justify-center rounded-md border border-input bg-background px-8 text-sm font-medium shadow-sm transition-colors hover:bg-accent hover:text-accent-foreground"
            >
              Learn More
            </Link>
          </div>
        </div>
      </section>

      {/* Features Section */}
      <section id="features" className="container py-16 bg-muted/50 rounded-3xl">
        <div className="text-center space-y-4 mb-12">
          <h2 className="text-3xl font-bold tracking-tighter">Powerful Features</h2>
          <p className="text-muted-foreground max-w-2xl mx-auto">
            Everything you need to grow your Etsy business
          </p>
        </div>
        <div className="grid gap-8 md:grid-cols-2 lg:grid-cols-3">
          <div className="flex flex-col items-center text-center p-6 bg-background rounded-lg shadow-sm">
            <Store className="h-12 w-12 mb-4 text-primary" />
            <h3 className="text-xl font-semibold mb-2">Shop Analyzer</h3>
            <p className="text-muted-foreground">
              Analyze any Etsy shop to uncover sales data, top products, and growth strategies.
            </p>
          </div>
          <div className="flex flex-col items-center text-center p-6 bg-background rounded-lg shadow-sm">
            <Search className="h-12 w-12 mb-4 text-primary" />
            <h3 className="text-xl font-semibold mb-2">Keyword Research</h3>
            <p className="text-muted-foreground">
              Discover high-volume, low-competition keywords that drive traffic and sales.
            </p>
          </div>
          <div className="flex flex-col items-center text-center p-6 bg-background rounded-lg shadow-sm">
            <TrendingUp className="h-12 w-12 mb-4 text-primary" />
            <h3 className="text-xl font-semibold mb-2">Opportunity Finder</h3>
            <p className="text-muted-foreground">
              Find untapped market opportunities with our AI-powered scoring system.
            </p>
          </div>
          <div className="flex flex-col items-center text-center p-6 bg-background rounded-lg shadow-sm">
            <BarChart3 className="h-12 w-12 mb-4 text-primary" />
            <h3 className="text-xl font-semibold mb-2">Market Trends</h3>
            <p className="text-muted-foreground">
              Stay ahead with real-time trend analysis and seasonal insights.
            </p>
          </div>
        </div>
      </section>

      {/* CTA Section */}
      <section className="container py-24">
        <div className="bg-primary rounded-3xl p-12 text-center text-primary-foreground">
          <h2 className="text-3xl font-bold mb-4">Ready to Grow Your Etsy Business?</h2>
          <p className="text-lg opacity-90 mb-8 max-w-2xl mx-auto">
            Join thousands of successful sellers using Etsy Intelligence to make data-driven decisions.
          </p>
          <Link 
            href="/dashboard" 
            className="inline-flex h-12 items-center justify-center rounded-md bg-background px-8 text-sm font-medium text-primary shadow transition-colors hover:bg-background/90"
          >
            Get Started Free
          </Link>
        </div>
      </section>

      {/* Footer */}
      <footer className="border-t py-12">
        <div className="container flex flex-col md:flex-row justify-between items-center gap-6">
          <div className="flex items-center gap-2">
            <Store className="h-5 w-5" />
            <span className="font-semibold">Etsy Intelligence</span>
          </div>
          <p className="text-sm text-muted-foreground">
            © 2024 Etsy Intelligence. All rights reserved.
          </p>
        </div>
      </footer>
    </div>
  );
}
