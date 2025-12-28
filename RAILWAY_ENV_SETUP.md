# 🚂 RAILWAY ENVIRONMENT VARIABLES KURULUMU

## ❌ HATA:
```
unknown url type: 'None/rest/v1/yakit'
```

**Sebep:** Railway'de Supabase environment variables tanımlanmamış!

---

## ✅ ÇÖZÜM:

### ADIM 1: Railway Dashboard'a Git

1. **[Railway.app](https://railway.app)** → Project'e gir
2. **Variables** sekmesine tıkla

### ADIM 2: Bu Değişkenleri Ekle

**Variable eklemek için:**
- **"New Variable"** butonuna bas
- Her satırı ayrı ayrı ekle:

```
SUPABASE_URL=https://qlwycqwquapwwgfysscy.supabase.co
```

```
SUPABASE_ANAHTAR=eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJzdXBhYmFzZSIsInJlZiI6InFsd3ljcXdxdWFwd3dnZnlzc2N5Iiwicm9sZSI6ImFub24iLCJpYXQiOjE3NTk0MTY0MTcsImV4cCI6MjA3NDk5MjQxN30.zSxr_iw0E6wS8fSebX4gFh_YYv2GYDU3UtRj_N2o4qY
```

```
SECRET_KEY=kargo-analiz-gizli-anahtar-2025-6f8a9b2c
```

### ADIM 3: Vite Variables (Opsiyonel - Frontend için)

```
VITE_SUPABASE_URL=https://qlwycqwquapwwgfysscy.supabase.co
```

```
VITE_SUPABASE_ANON_KEY=eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJzdXBhYmFzZSIsInJlZiI6InFsd3ljcXdxdWFwd3dnZnlzc2N5Iiwicm9sZSI6ImFub24iLCJpYXQiOjE3NTk0MTY0MTcsImV4cCI6MjA3NDk5MjQxN30.zSxr_iw0E6wS8fSebX4gFh_YYv2GYDU3UtRj_N2o4qY
```

### ADIM 4: Deploy Et

Variables ekledikten sonra Railway **otomatik olarak redeploy edecek**.

Veya manuel olarak:
- **Deployments** sekmesi → **Redeploy** butonu

---

## 🎯 HIZLI YÖNTEM: Toplu Ekleme

Railway Variables sayfasında **"Raw Editor"** veya **"Add Multiple"** varsa şunu yapıştır:

```
SUPABASE_URL=https://qlwycqwquapwwgfysscy.supabase.co
SUPABASE_ANAHTAR=eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJzdXBhYmFzZSIsInJlZiI6InFsd3ljcXdxdWFwd3dnZnlzc2N5Iiwicm9sZSI6ImFub24iLCJpYXQiOjE3NTk0MTY0MTcsImV4cCI6MjA3NDk5MjQxN30.zSxr_iw0E6wS8fSebX4gFh_YYv2GYDU3UtRj_N2o4qY
SECRET_KEY=kargo-analiz-gizli-anahtar-2025-6f8a9b2c
VITE_SUPABASE_URL=https://qlwycqwquapwwgfysscy.supabase.co
VITE_SUPABASE_ANON_KEY=eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJzdXBhYmFzZSIsInJlZiI6InFsd3ljcXdxdWFwd3dnZnlzc2N5Iiwicm9sZSI6ImFub24iLCJpYXQiOjE3NTk0MTY0MTcsImV4cCI6MjA3NDk5MjQxN30.zSxr_iw0E6wS8fSebX4gFh_YYv2GYDU3UtRj_N2o4qY
```

---

## ✅ KONTROL:

Deploy başarılı olduktan sonra:

1. Railway Dashboard → **Logs**
2. Şu satırları görmelisin:
   ```
   🚀 Starting Kargo Takip application...
   PORT: 3000
   ✅ Supabase bağlantısı başarılı
   ```

3. Uygulamayı aç → **Veri Yükleme** sayfası
4. Excel dosyasını yükle → **Başarıyla yüklenecek!** ✅

---

## 📸 EKRAN GÖRÜNTÜLERİ:

### Railway Variables Sayfası:
```
┌─────────────────────────────────────────────┐
│ Variables                                    │
├─────────────────────────────────────────────┤
│ [+ New Variable]                            │
│                                              │
│ SUPABASE_URL                                │
│ https://qlwycqwquapwwgfysscy.supabase.co   │
│                                              │
│ SUPABASE_ANAHTAR                            │
│ eyJhbGci... (long token)                    │
│                                              │
│ SECRET_KEY                                   │
│ kargo-analiz-gizli-anahtar-2025-6f8a9b2c    │
└─────────────────────────────────────────────┘
```

---

## ⚠️ ÖNEMLİ:

1. **.env dosyasını ASLA GitHub'a push etme!** (gitignore'da zaten var)
2. Variables Railway'de **şifreli** olarak saklanır
3. Her variable eklemesi **otomatik redeploy** tetikler
4. Variables değişince uygulama yeniden başlar

---

## 🆘 SORUN ÇÖZÜMÜ:

### "Hala bağlanmıyor"
```bash
# Railway logs kontrol et
railway logs
```

### "None/rest/v1 hatası devam ediyor"
- Variables'ı **silip tekrar ekle**
- Manuel **Redeploy** yap

### "Supabase connection refused"
- URL'nin sonunda **/** olmamalı
- Doğru: `https://xxx.supabase.co`
- Yanlış: `https://xxx.supabase.co/`

---

**Variables eklenince her şey çalışacak!** 🎉
