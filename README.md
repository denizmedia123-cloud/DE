# 🎮 Steam Free Games - Ücretsiz Oyun Ekleme Aracı

## ⚡ HIZLI BAŞLANGIÇ

### 1. Python Kur
- https://python.org adresinden Python 3.8+ indir
- Kurarken **"Add Python to PATH"** seçeneğini İŞARETLE!

### 2. Çalıştır
```bash
python steam_free_games.py
```

### 3. EXE'ye Çevir (İsteğe Bağlı)
```bash
pip install pyinstaller
pyinstaller --onefile --windowed --name="SteamFreeGames" steam_free_games.py
```
→ `dist/` klasöründe **SteamFreeGames.exe** oluşur!

---

## 🎮 NASIL ÇALIŞIR?

1. **SteamCMD İndir** butonuna bas (ilk seferde gerekli)
2. Ücretsiz oyunlar listesinden istediğini seç
3. **"Seçili Oyunu Ekle"** butonuna bas
4. Steam'i yeniden başlat → Oyun kütüphanende!

---

## 📝 KENDİ OYUNUNU EKLE

`steam_free_games.py` dosyasını aç, `UCRETSIZ_OYUNLAR` listesini bul:

```python
    # === BURAYA KENDİ ÜCRETSİZ OYUNLARINI EKLE! ===
    {"name": "Oyun Adı", "appid": 123456, "genre": "Tür", "size": "5 GB", "rating": 4.0, "developer": "Geliştirici"},
```

### AppID Nereden Bulunur?
1. https://steamdb.info adresine git
2. Oyunu arat
3. AppID numarasını kopyala

---

## ✅ YASAL MI?

**EVET!** Bu araç sadece **gerçekten ücretsiz** (Free to Play) oyunları ekler:
- Counter-Strike 2, Dota 2, Team Fortress 2
- Apex Legends, Warframe, Path of Exile
- Ve 50+ daha fazla ücretsiz oyun

Bunlar Steam'de zaten bedava olan oyunlar. Sadece kütüphanenize otomatik ekliyoruz.

---

## 🛠️ SORUN GİDERME

**S: SteamCMD indirilemiyor?**
C: Antivirüs engelliyor olabilir. İstisna ekleyin.

**S: Oyun eklenmiyor?**
C: Steam'in açık olduğundan emin olun.

**S: Oyun kütüphanemde görünmüyor?**
C: Steam'i tamamen kapatıp yeniden açın.

---

## 📞 İLETİŞİM
Sorun yaşarsanız Discord'dan ulaşın.
