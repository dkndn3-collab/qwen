# 🚀 Vercel Deployment Guide

Etsy Intelligence Frontend'i Vercel'de yayınlamak için bu adımları takip edin.

## 📋 Önkoşullar

- [ ] GitHub hesabı
- [ ] Vercel hesabı (ücretsiz)
- [ ] Backend API çalışıyor olmalı

## 🔧 Adım 1: Environment Değişkenlerini Ayarla

### `.env.local` dosyası oluştur (yerel geliştirme için)

```bash
cd frontend
cp .env.example .env.local
```

### `.env.local` içeriği:
```bash
# API Configuration
NEXT_PUBLIC_API_URL=http://localhost:8000/api

# App Configuration
NEXT_PUBLIC_APP_NAME=Etsy Intelligence
NEXT_PUBLIC_ENVIRONMENT=development
```

## 📤 Adım 2: GitHub'a Push Et

```bash
cd /workspace/etsy-intelligence/frontend

# Git initialize (eğer yoksa)
git init
git add .
git commit -m "Initial commit - Vercel ready frontend"

# Remote repository'e push et
git remote add origin https://github.com/YOUR_USERNAME/etsy-intelligence.git
git branch -M main
git push -u origin main
```

## 🌐 Adım 3: Vercel'de Deploy Et

### Seçenek A: Vercel Dashboard ile (Önerilen)

1. [vercel.com](https://vercel.com) adresine git
2. **Add New Project** tıkla
3. GitHub repository'ni seç (`etsy-intelligence`)
4. **Framework Preset**: Next.js (otomatik algılanır)
5. **Root Directory**: `frontend` (frontend klasörünü seç)
6. **Environment Variables** ekle:
   ```
   NEXT_PUBLIC_API_URL = https://api.yourdomain.com/api
   NEXT_PUBLIC_APP_NAME = Etsy Intelligence
   NEXT_PUBLIC_ENVIRONMENT = production
   ```
7. **Deploy** tıkla!

### Seçenek B: Vercel CLI ile

```bash
# Vercel CLI yükle
npm install -g vercel

# Login
vercel login

# Deploy
cd frontend
vercel

# Production deploy
vercel --prod
```

## ⚙️ Adım 4: Environment Variables Güncelle

Production'da backend API URL'inizi güncelleyin:

1. Vercel Dashboard → Project → Settings → Environment Variables
2. `NEXT_PUBLIC_API_URL` değerini production backend URL'inizle değiştirin
3. **Redeploy** edin

## 🔗 Adım 5: Custom Domain (Opsiyonel)

1. Vercel Dashboard → Project → Settings → Domains
2. Domain ekleyin (örn: `etsyintelligence.com`)
3. DNS ayarlarını yapın

## ✅ Deployment Checklist

- [ ] GitHub repository oluşturuldu
- [ ] Kod push edildi
- [ ] Vercel project oluşturuldu
- [ ] Environment variables ayarlandı
- [ ] İlk deployment başarılı
- [ ] Backend API URL production olarak ayarlandı
- [ ] Custom domain eklendi (opsiyonel)

## 🎯 vercel.json Yapılandırması

Proje kökünde `vercel.json` dosyası mevcut:

```json
{
  "framework": "nextjs",
  "buildCommand": "npm run build",
  "devCommand": "npm run dev",
  "installCommand": "npm install",
  "outputDirectory": ".next",
  "regions": ["iad1"],
  "headers": [...],
  "rewrites": [...],
  "env": {...}
}
```

### Özellikler:
- ✅ **Security Headers**: XSS, Clickjacking koruması
- ✅ **CORS**: API çağrıları için yapılandırıldı
- ✅ **API Rewrites**: `/api/*` istekleri backend'e yönlendirilir
- ✅ **Environment Variables**: Build-time ve runtime env'ler
- ✅ **Region**: US East (iad1)

## 🐛 Troubleshooting

### Build hatası alıyorum
```bash
# Yerelde test et
npm run build

# Hataları düzelt
npm run lint
npm run type-check
```

### API çağrıları çalışmıyor
- `NEXT_PUBLIC_API_URL` doğru mu?
- CORS headers ayarlandı mı?
- Backend çalışıyor mu?

### Static export hatası
- `next.config.ts` dosyasını kontrol edin
- SSR özellikleri kullanılıyorsa `output: 'standalone'` ekleyin

## 📊 Deployment Sonrası

1. **Analytics**: Vercel Analytics etkinleştirin
2. **Speed Insights**: Vercel Speed Insights ekleyin
3. **Error Monitoring**: Sentry veya benzeri servis entegre edin
4. **CI/CD**: GitHub Actions ile otomatik deploy

## 🔐 Güvenlik Notları

- `.env` dosyalarını asla commit etmeyin
- API keys ve secret'ları Vercel Environment Variables'ta saklayın
- Production'da HTTPS zorunludur (Vercel otomatik sağlar)

## 📚 Faydalı Linkler

- [Vercel Next.js Docs](https://vercel.com/docs/frameworks/nextjs)
- [Vercel Environment Variables](https://vercel.com/docs/environment-variables)
- [Next.js Deployment](https://nextjs.org/docs/deployment)

---

**Hazırsınız!** 🎉 Frontend'iniz Vercel'de yayında.
