# 🚀 GITHUB'A PUSH YAPMA REHBERİ

## ADIM 1️⃣: GitHub'da Repository Oluştur

1. [GitHub.com](https://github.com) giriş yap
2. Sağ üst köşe → **"+"** → **"New repository"**
3. Repository adı: `kargo-takip-app` (veya istediğin isim)
4. **Public** veya **Private** seç
5. ⚠️ **README, .gitignore veya license EKLEME** (boş repo olmalı)
6. **"Create repository"** bas

## ADIM 2️⃣: Terminal Komutları

GitHub sayfasında gösterilen komutları KULLANMA. Bunları kullan:

### Terminal/CMD/PowerShell'i Aç:

```bash
# Proje klasörüne git
cd C:\Users\YourUsername\kargo-takip-project

# Git'i başlat
git init

# Tüm dosyaları ekle
git add .

# İlk commit
git commit -m "feat: Railway deployment + Excel yükleme tamamlandı"

# Ana branch'i main yap (eğer master ise)
git branch -M main

# GitHub remote ekle (KENDI REPO ADRESİNİ YAZ)
git remote add origin https://github.com/KULLANICI_ADI/kargo-takip-app.git

# Push yap
git push -u origin main
```

## 🔑 GitHub Authentication (İlk Push'ta Sorulur):

### Yöntem 1: Personal Access Token (Önerilen)

1. GitHub → Settings → Developer settings → Personal access tokens → Tokens (classic)
2. **"Generate new token"** → **"Generate new token (classic)"**
3. Token adı: `Railway Deploy`
4. **Tüm "repo" checkboxlarını** işaretle
5. Scroll down → **"Generate token"**
6. ⚠️ **Token'ı kopyala** (bir daha göremezsin!)
7. Push yaparken:
   - Username: GitHub kullanıcı adın
   - Password: **Token'ı yapıştır**

### Yöntem 2: GitHub CLI (Kolay)

```bash
# GitHub CLI kur: https://cli.github.com/
# Sonra:
gh auth login
# Tarayıcıda giriş yap
```

## ADIM 3️⃣: Railway'e Bağla

1. Railway Dashboard → Project → **Settings**
2. **Connect Repo** veya **GitHub** butonuna bas
3. Repo'nu seç: `kargo-takip-app`
4. **Deploy** butonuna bas

✅ **Railway otomatik olarak deploy edecek!**

---

## 🔄 SONRADAN YAPILAN DEĞİŞİKLİKLER İÇİN:

```bash
# Değişiklikleri ekle
git add .

# Commit
git commit -m "fix: Bir şeyler düzelttim"

# Push
git push
```

Railway otomatik olarak yeni versiyonu deploy edecek!

---

## ⚠️ YAYGIN HATALAR:

### 1. "Permission denied"
**Çözüm:** Personal Access Token kullan (şifre yerine)

### 2. "Repository not found"
**Çözüm:** Remote URL'i kontrol et:
```bash
git remote -v
git remote set-url origin https://github.com/KULLANICI_ADI/REPO_ADI.git
```

### 3. "Failed to push some refs"
**Çözüm:**
```bash
git pull origin main --rebase
git push origin main
```

---

## 📋 HIZLI KONTROL LİSTESİ:

- [ ] GitHub'da repository oluşturdun mu?
- [ ] Repository **boş** mu? (README eklemedik mi?)
- [ ] `git init` yaptın mı?
- [ ] `git add .` yaptın mı?
- [ ] `git commit` yaptın mı?
- [ ] Remote URL doğru mu?
- [ ] Personal Access Token aldın mı?
- [ ] Push başarılı oldu mu?
- [ ] Railway'e repo bağladın mı?

---

## 🆘 SORUN ÇIKARSA:

```bash
# Her şeyi sıfırla
rm -rf .git
git init
git add .
git commit -m "Initial commit"
git remote add origin SENIN_REPO_URL
git push -u origin main
```

Başarılar! 🎉
