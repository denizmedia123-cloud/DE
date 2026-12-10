# 🎮 STEAM TOOLS - Kurulum ve Kullanım Rehberi

## 📋 Gereksinimler
- Python 3.8+ (https://python.org indir)
- Windows 10/11
- Steam yüklü olmalı

---

## 🚀 HIZLI BAŞLANGIÇ

### 1. Python Kurulumu
```
Python'u indirirken "Add Python to PATH" seçeneğini İŞARETLE!
```

### 2. Gerekli Paketleri Kur
CMD'yi aç ve yaz:
```
pip install requests
```

### 3. Çalıştır
```
python steam_tools.py
```

---

## 📦 EXE'YE ÇEVİRME (Kalıcı .exe dosyası oluştur)

### Adım 1: PyInstaller Kur
```
pip install pyinstaller
```

### Adım 2: EXE Oluştur
```
pyinstaller --onefile --windowed --name="SteamTools" steam_tools.py
```

### Adım 3: EXE'ni Bul
```
dist/ klasöründe "SteamTools.exe" dosyasını bulacaksın!
```

---

## 🎮 KENDİ OYUNUNU EKLEME

`steam_tools.py` dosyasını notepad ile aç.

`OYUNLAR` listesini bul ve sonuna ekle:

```python
    # === KENDİ OYUNLARINI BURAYA EKLE! ===
    {"name": "Benim Oyunum", "appid": 123456, "genre": "Aksiyon", "size": "5 GB", "rating": 5.0},
    {"name": "Başka Oyun", "appid": 789012, "genre": "RPG", "size": "10 GB", "rating": 4.8},
```

### AppID Nereden Bulunur?
1. https://steamdb.info adresine git
2. Oyun adını arat
3. AppID numarasını kopyala

### Format:
```python
{"name": "Oyun Adı", "appid": SteamAppID, "genre": "Tür", "size": "Boyut", "rating": Puan}
```

---

## 🛠️ GELİŞMİŞ EXE DERLEME (İcon ile)

Eğer özel bir icon istiyorsan:

```
pyinstaller --onefile --windowed --icon=icon.ico --name="SteamTools" --add-data "icon.ico;." steam_tools.py
```

---

## ❓ SIK SORULAN SORULAR

**S: Lisans hatası alıyorum?**
C: Ayarlardan "Altyapıyı Kur / Onar" butonuna bas.

**S: Oyun eklenmiyor?**
C: Steam'in açık olduğundan emin ol. Yönetici olarak çalıştır.

**S: EXE açılmıyor?**
C: Antivirüs engelliyor olabilir. İstisna ekle.

---

## 📞 İLETİŞİM
Discord: discord.gg/steamtools

---

*Bu bir araç uygulamasıdır. Sorumluluk kullanıcıya aittir.*
