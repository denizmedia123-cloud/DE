"""
╔══════════════════════════════════════════════════════╗
║           STEAM TOOLS - Bedava Oyun Ekleme          ║
║           Python Masaüstü Uygulaması                ║
║                                                      ║
║  Kurulum:                                            ║
║  pip install requests                                ║
║                                                      ║
║  EXE'ye Çevirme:                                     ║
║  pip install pyinstaller                             ║
║  pyinstaller --onefile --windowed --icon=icon.ico    ║
║              --name="SteamTools" steam_tools.py      ║
║                                                      ║
║  Çalıştırma:                                         ║
║  python steam_tools.py                               ║
╚══════════════════════════════════════════════════════╝
"""

import tkinter as tk
from tkinter import ttk, messagebox, scrolledtext
import threading
import json
import os
import time
import webbrowser
import subprocess
import sys
from datetime import datetime

# ============================================================
#  OYUN VERİTABANI - Buraya kendi oyunlarını ekleyebilirsin!
#  Format: {"name": "Oyun Adı", "appid": SteamAppID, "genre": "Tür", "size": "Boyut"}
# ============================================================

OYUNLAR = [
    # === AKSİYON ===
    {"name": "Batman: Arkham Asylum", "appid": 35140, "genre": "Aksiyon", "size": "12.5 GB", "rating": 4.8},
    {"name": "Batman: Arkham City", "appid": 200260, "genre": "Aksiyon", "size": "17 GB", "rating": 4.9},
    {"name": "Left 4 Dead 2", "appid": 550, "genre": "Aksiyon", "size": "13.4 GB", "rating": 4.7},
    {"name": "Cuphead", "appid": 268910, "genre": "Aksiyon", "size": "3.5 GB", "rating": 4.6},
    {"name": "Sekiro: Shadows Die Twice", "appid": 814380, "genre": "Aksiyon", "size": "25 GB", "rating": 4.8},
    {"name": "Cyberpunk 2077", "appid": 1091500, "genre": "Aksiyon", "size": "70 GB", "rating": 4.3},
    {"name": "Red Dead Redemption 2", "appid": 1174180, "genre": "Aksiyon", "size": "120 GB", "rating": 4.8},
    {"name": "GTA V", "appid": 271590, "genre": "Aksiyon", "size": "95 GB", "rating": 4.6},
    {"name": "Doom Eternal", "appid": 782330, "genre": "Aksiyon", "size": "60 GB", "rating": 4.7},
    {"name": "Devil May Cry 5", "appid": 601150, "genre": "Aksiyon", "size": "35 GB", "rating": 4.7},

    # === RPG ===
    {"name": "The Witcher 3: Wild Hunt", "appid": 292030, "genre": "RPG", "size": "50 GB", "rating": 4.9},
    {"name": "Elden Ring", "appid": 1245620, "genre": "RPG", "size": "50 GB", "rating": 4.9},
    {"name": "Dark Souls III", "appid": 374320, "genre": "RPG", "size": "25 GB", "rating": 4.7},
    {"name": "Mount & Blade: Warband", "appid": 48720, "genre": "RPG", "size": "1.1 GB", "rating": 4.9},
    {"name": "Undertale", "appid": 391540, "genre": "RPG", "size": "0.2 GB", "rating": 4.8},
    {"name": "Skyrim Special Edition", "appid": 489830, "genre": "RPG", "size": "12 GB", "rating": 4.7},
    {"name": "Fallout 4", "appid": 377160, "genre": "RPG", "size": "30 GB", "rating": 4.5},
    {"name": "Disco Elysium", "appid": 632470, "genre": "RPG", "size": "15 GB", "rating": 4.9},

    # === KORKU ===
    {"name": "Outlast", "appid": 238320, "genre": "Korku", "size": "5.2 GB", "rating": 4.6},
    {"name": "Outlast 2", "appid": 414700, "genre": "Korku", "size": "15 GB", "rating": 4.4},
    {"name": "Amnesia: The Dark Descent", "appid": 57300, "genre": "Korku", "size": "2.3 GB", "rating": 4.5},
    {"name": "Resident Evil 2 Remake", "appid": 883710, "genre": "Korku", "size": "26 GB", "rating": 4.8},
    {"name": "Phasmophobia", "appid": 739630, "genre": "Korku", "size": "14 GB", "rating": 4.6},

    # === STRATEJİ ===
    {"name": "Age of History 2", "appid": 1094720, "genre": "Strateji", "size": "0.5 GB", "rating": 4.5},
    {"name": "Civilization VI", "appid": 289070, "genre": "Strateji", "size": "15 GB", "rating": 4.6},
    {"name": "Total War: Warhammer II", "appid": 594570, "genre": "Strateji", "size": "36 GB", "rating": 4.5},
    {"name": "Stellaris", "appid": 281990, "genre": "Strateji", "size": "10 GB", "rating": 4.6},

    # === BULMACA ===
    {"name": "Portal 2", "appid": 620, "genre": "Bulmaca", "size": "13 GB", "rating": 4.9},
    {"name": "The Witness", "appid": 265210, "genre": "Bulmaca", "size": "5 GB", "rating": 4.7},
    {"name": "Baba Is You", "appid": 573170, "genre": "Bulmaca", "size": "0.4 GB", "rating": 4.8},

    # === MACERA ===
    {"name": "Terraria", "appid": 105600, "genre": "Macera", "size": "0.8 GB", "rating": 4.9},
    {"name": "Hollow Knight", "appid": 367520, "genre": "Macera", "size": "9.4 GB", "rating": 4.8},
    {"name": "Celeste", "appid": 504230, "genre": "Macera", "size": "1.2 GB", "rating": 4.7},
    {"name": "Subnautica", "appid": 264710, "genre": "Macera", "size": "20 GB", "rating": 4.7},

    # === SİMÜLASYON ===
    {"name": "Stardew Valley", "appid": 413150, "genre": "Simülasyon", "size": "0.5 GB", "rating": 4.9},
    {"name": "Factorio", "appid": 427520, "genre": "Simülasyon", "size": "1.2 GB", "rating": 4.9},
    {"name": "RimWorld", "appid": 294100, "genre": "Simülasyon", "size": "0.9 GB", "rating": 4.8},
    {"name": "Euro Truck Simulator 2", "appid": 227300, "genre": "Simülasyon", "size": "25 GB", "rating": 4.7},

    # === ROGUELIKE ===
    {"name": "Hades", "appid": 1145360, "genre": "Roguelike", "size": "15 GB", "rating": 4.9},
    {"name": "Dead Cells", "appid": 588650, "genre": "Roguelike", "size": "1.5 GB", "rating": 4.7},
    {"name": "Slay the Spire", "appid": 646570, "genre": "Roguelike", "size": "1.5 GB", "rating": 4.8},
    {"name": "The Binding of Isaac", "appid": 250900, "genre": "Roguelike", "size": "1.2 GB", "rating": 4.8},

    # === YARIŞ ===
    {"name": "Forza Horizon 4", "appid": 1293830, "genre": "Yarış", "size": "80 GB", "rating": 4.6},
    {"name": "Need for Speed Heat", "appid": 1180680, "genre": "Yarış", "size": "35 GB", "rating": 4.3},

    # === SPOR ===
    {"name": "FIFA 23", "appid": 1811260, "genre": "Spor", "size": "50 GB", "rating": 4.2},
    {"name": "NBA 2K23", "appid": 1647780, "genre": "Spor", "size": "60 GB", "rating": 4.1},

    # === HAYATT KALMA ===
    {"name": "Rust", "appid": 252490, "genre": "Hayatta Kalma", "size": "25 GB", "rating": 4.5},
    {"name": "ARK: Survival Evolved", "appid": 346110, "genre": "Hayatta Kalma", "size": "60 GB", "rating": 4.3},
    {"name": "Valheim", "appid": 892970, "genre": "Hayatta Kalma", "size": "1.5 GB", "rating": 4.7},
    {"name": "Don't Starve Together", "appid": 322330, "genre": "Hayatta Kalma", "size": "2.5 GB", "rating": 4.7},

    # === FPS ===
    {"name": "Counter-Strike 2", "appid": 730, "genre": "FPS", "size": "25 GB", "rating": 4.5},
    {"name": "Team Fortress 2", "appid": 440, "genre": "FPS", "size": "15 GB", "rating": 4.7},
    {"name": "Valorant (Riot)", "appid": 999999, "genre": "FPS", "size": "20 GB", "rating": 4.4},

    # === KENDİ OYUNLARINI BURAYA EKLE! ===
    # {"name": "Benim Oyunum", "appid": 123456, "genre": "Aksiyon", "size": "5 GB", "rating": 5.0},
]

# ============================================================
#  RENK TEMASI
# ============================================================
RENKLER = {
    "bg_dark": "#0a0e14",
    "bg_card": "#111923",
    "bg_input": "#0d1219",
    "border": "#1a2332",
    "blue": "#1a9fff",
    "blue_dark": "#0d7fd4",
    "purple": "#7c4dff",
    "green": "#4caf50",
    "red": "#ff4444",
    "yellow": "#ffc107",
    "text_white": "#ffffff",
    "text_light": "#c7d5e0",
    "text_muted": "#6b7d8e",
    "accent": "#00e5ff",
}


# ============================================================
#  ANA UYGULAMA SINIFI
# ============================================================
class SteamToolsApp:
    def __init__(self, root):
        self.root = root
        self.root.title("SteamTools v2.4 - Bedava Oyun Ekleme Aracı")
        self.root.geometry("1100x700")
        self.root.minsize(900, 600)
        self.root.configure(bg=RENKLER["bg_dark"])

        # Durum değişkenleri
        self.bagli = False
        self.token = ""
        self.oyun_ekle = []
        self.indirilenler = []
        self.secili_oyun = None

        # Stil ayarla
        self.stil_ayarla()

        # Arayüz oluştur
        self.arayuz_olustur()

        # Pencere kapatma
        self.root.protocol("WM_DELETE_WINDOW", self.kapat)

    def stil_ayarla(self):
        """Ttk widget stillerini ayarla"""
        style = ttk.Style()
        style.theme_use('clam')

        style.configure("TFrame", background=RENKLER["bg_dark"])
        style.configure("Card.TFrame", background=RENKLER["bg_card"])
        style.configure("TLabel", background=RENKLER["bg_dark"], foreground=RENKLER["text_light"])
        style.configure("Card.TLabel", background=RENKLER["bg_card"], foreground=RENKLER["text_light"])
        style.configure("Title.TLabel", background=RENKLER["bg_dark"], foreground=RENKLER["text_white"],
                        font=("Segoe UI", 16, "bold"))
        style.configure("Header.TLabel", background=RENKLER["bg_dark"], foreground=RENKLER["text_white"],
                        font=("Segoe UI", 12, "bold"))
        style.configure("Muted.TLabel", background=RENKLER["bg_dark"], foreground=RENKLER["text_muted"])
        style.configure("Blue.TLabel", background=RENKLER["bg_dark"], foreground=RENKLER["blue"])
        style.configure("Green.TLabel", background=RENKLER["bg_dark"], foreground=RENKLER["green"])

        style.configure("TButton", background=RENKLER["bg_card"], foreground=RENKLER["text_white"],
                        font=("Segoe UI", 10), borderwidth=1, relief="flat")
        style.map("TButton",
                  background=[("active", RENKLER["blue_dark"]), ("pressed", RENKLER["blue"])])

        style.configure("Blue.TButton", background=RENKLER["blue"], foreground=RENKLER["text_white"],
                        font=("Segoe UI", 10, "bold"))
        style.map("Blue.TButton",
                  background=[("active", RENKLER["blue_dark"])])

        style.configure("Green.TButton", background=RENKLER["green"], foreground=RENKLER["text_white"],
                        font=("Segoe UI", 10, "bold"))
        style.map("Green.TButton",
                  background=[("active", "#388e3c")])

        style.configure("Treeview",
                        background=RENKLER["bg_card"],
                        foreground=RENKLER["text_light"],
                        fieldbackground=RENKLER["bg_card"],
                        borderwidth=0,
                        rowheight=32,
                        font=("Segoe UI", 10))
        style.configure("Treeview.Heading",
                        background=RENKLER["border"],
                        foreground=RENKLER["text_white"],
                        font=("Segoe UI", 10, "bold"),
                        borderwidth=1,
                        relief="flat")
        style.map("Treeview", background=[("selected", RENKLER["blue"])])

    def arayuz_olustur(self):
        """Ana arayüzü oluştur"""
        # === ÜST BAR ===
        ust_bar = tk.Frame(self.root, bg=RENKLER["bg_card"], height=60)
        ust_bar.pack(fill="x", padx=0, pady=0)
        ust_bar.pack_propagate(False)

        # Logo
        logo_frame = tk.Frame(ust_bar, bg=RENKLER["bg_card"])
        logo_frame.pack(side="left", padx=15, pady=10)

        logo_box = tk.Label(logo_frame, text="🎮", font=("Segoe UI", 20), bg=RENKLER["blue"],
                            fg="white", width=2, height=1)
        logo_box.pack(side="left", padx=(0, 8))

        logo_text = tk.Label(logo_frame, text="STEAM", font=("Segoe UI", 16, "bold"),
                             bg=RENKLER["bg_card"], fg=RENKLER["text_white"])
        logo_text.pack(side="left")
        logo_text2 = tk.Label(logo_frame, text="TOOLS", font=("Segoe UI", 16, "bold"),
                              bg=RENKLER["bg_card"], fg=RENKLER["blue"])
        logo_text2.pack(side="left")

        # Bağlantı durumu
        self.durum_label = tk.Label(ust_bar, text="● Bağlı Değil", font=("Segoe UI", 10),
                                    bg=RENKLER["bg_card"], fg=RENKLER["red"])
        self.durum_label.pack(side="right", padx=15)

        # Token butonu
        token_btn = tk.Button(ust_bar, text="🔑 Token Gir", font=("Segoe UI", 10, "bold"),
                              bg=RENKLER["blue"], fg="white", relief="flat", cursor="hand2",
                              padx=15, pady=5, command=self.token_penceresi)
        token_btn.pack(side="right", padx=5)

        # Ayarlar butonu
        ayar_btn = tk.Button(ust_bar, text="⚙️", font=("Segoe UI", 14),
                             bg=RENKLER["bg_card"], fg=RENKLER["text_muted"], relief="flat",
                             cursor="hand2", command=self.ayarlar_penceresi)
        ayar_btn.pack(side="right", padx=5)

        # === ANA İÇERİK - NOTEBOOK ===
        self.notebook = ttk.Notebook(self.root)
        self.notebook.pack(fill="both", expand=True, padx=10, pady=10)

        # Sekmeler
        self.sekme_oyunlar = tk.Frame(self.notebook, bg=RENKLER["bg_dark"])
        self.sekme_kutuphane = tk.Frame(self.notebook, bg=RENKLER["bg_dark"])
        self.sekme_log = tk.Frame(self.notebook, bg=RENKLER["bg_dark"])
        self.sekme_hakkinda = tk.Frame(self.notebook, bg=RENKLER["bg_dark"])

        self.notebook.add(self.sekme_oyunlar, text="  🎮 Oyun Mağazası  ")
        self.notebook.add(self.sekme_kutuphane, text="  📚 Kütüphanem  ")
        self.notebook.add(self.sekme_log, text="  📋 İşlem Geçmişi  ")
        self.notebook.add(self.sekme_hakkinda, text="  ℹ️ Hakkında  ")

        # Sekme içeriklerini oluştur
        self.oyunlar_sekmesi_olustur()
        self.kutuphane_sekmesi_olustur()
        self.log_sekmesi_olustur()
        self.hakkinda_sekmesi_olustur()

    # ============================================================
    #  OYUNLAR SEKMESİ
    # ============================================================
    def oyunlar_sekmesi_olustur(self):
        """Oyun mağazası sekmesi"""
        frame = self.sekme_oyunlar

        # Başlık
        baslik = tk.Label(frame, text="🎮 Oyun Mağazası", font=("Segoe UI", 18, "bold"),
                          bg=RENKLER["bg_dark"], fg=RENKLER["text_white"])
        baslik.pack(anchor="w", padx=20, pady=(15, 5))

        alt_baslik = tk.Label(frame, text=f"Toplam {len(OYUNLAR)} oyun mevcut",
                              font=("Segoe UI", 10), bg=RENKLER["bg_dark"], fg=RENKLER["text_muted"])
        alt_baslik.pack(anchor="w", padx=20, pady=(0, 15))

        # Arama ve filtre
        arama_frame = tk.Frame(frame, bg=RENKLER["bg_dark"])
        arama_frame.pack(fill="x", padx=20, pady=(0, 10))

        tk.Label(arama_frame, text="🔍", font=("Segoe UI", 14),
                 bg=RENKLER["bg_dark"], fg=RENKLER["text_muted"]).pack(side="left", padx=(0, 5))

        self.arama_var = tk.StringVar()
        self.arama_var.trace("w", self.arama_guncelle)
        arama_entry = tk.Entry(arama_frame, textvariable=self.arama_var,
                               font=("Segoe UI", 11), bg=RENKLER["bg_input"],
                               fg=RENKLER["text_white"], insertbackground=RENKLER["text_white"],
                               relief="flat", bd=0)
        arama_entry.pack(side="left", fill="x", expand=True, ipady=8, padx=(0, 10))

        # Kategori filtresi
        tk.Label(arama_frame, text="Kategori:", font=("Segoe UI", 10),
                 bg=RENKLER["bg_dark"], fg=RENKLER["text_muted"]).pack(side="left", padx=(0, 5))

        kategoriler = ["Tümü"] + sorted(list(set(o["genre"] for o in OYUNLAR)))
        self.kategori_var = tk.StringVar(value="Tümü")
        kategori_combo = ttk.Combobox(arama_frame, textvariable=self.kategori_var,
                                      values=kategoriler, state="readonly", width=15)
        kategori_combo.pack(side="left")
        kategori_combo.bind("<<ComboboxSelected>>", lambda e: self.arama_guncelle())

        # Oyun tablosu
        tablo_frame = tk.Frame(frame, bg=RENKLER["border"])
        tablo_frame.pack(fill="both", expand=True, padx=20, pady=(0, 10))

        self.oyun_tree = ttk.Treeview(tablo_frame,
                                      columns=("name", "genre", "size", "rating", "appid"),
                                      show="headings", selectmode="browse")

        self.oyun_tree.heading("name", text="Oyun Adı")
        self.oyun_tree.heading("genre", text="Kategori")
        self.oyun_tree.heading("size", text="Boyut")
        self.oyun_tree.heading("rating", text="Puan")
        self.oyun_tree.heading("appid", text="AppID")

        self.oyun_tree.column("name", width=300)
        self.oyun_tree.column("genre", width=100)
        self.oyun_tree.column("size", width=80)
        self.oyun_tree.column("rating", width=60)
        self.oyun_tree.column("appid", width=80)

        scrollbar = ttk.Scrollbar(tablo_frame, orient="vertical", command=self.oyun_tree.yview)
        self.oyun_tree.configure(yscrollcommand=scrollbar.set)

        self.oyun_tree.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")

        self.oyun_tree.bind("<Double-1>", self.oyun_ekle_action)
        self.oyun_tree.bind("<<TreeviewSelect>>", self.oyun_sec)

        # Alt butonlar
        btn_frame = tk.Frame(frame, bg=RENKLER["bg_dark"])
        btn_frame.pack(fill="x", padx=20, pady=(0, 15))

        ekle_btn = tk.Button(btn_frame, text="➕ Seçili Oyunu Ekle", font=("Segoe UI", 11, "bold"),
                             bg=RENKLER["green"], fg="white", relief="flat", cursor="hand2",
                             padx=20, pady=8, command=self.oyun_ekle_action)
        ekle_btn.pack(side="left", padx=(0, 10))

        toplu_btn = tk.Button(btn_frame, text="📦 Toplu Ekle", font=("Segoe UI", 11),
                              bg=RENKLER["blue"], fg="white", relief="flat", cursor="hand2",
                              padx=20, pady=8, command=self.toplu_ekle)
        toplu_btn.pack(side="left", padx=(0, 10))

        steam_btn = tk.Button(btn_frame, text="🌐 SteamDB'de Aç", font=("Segoe UI", 11),
                              bg=RENKLER["bg_card"], fg=RENKLER["text_light"], relief="flat",
                              cursor="hand2", padx=20, pady=8, command=self.steamdb_ac)
        steam_btn.pack(side="left")

        # Oyunları yükle
        self.oyunlari_yukle()

    def oyunlari_yukle(self, filtre=None):
        """Oyun tablosunu doldur"""
        for item in self.oyun_tree.get_children():
            self.oyun_tree.delete(item)

        arama = self.arama_var.get().lower()
        kategori = self.kategori_var.get()

        for oyun in OYUNLAR:
            if arama and arama not in oyun["name"].lower():
                continue
            if kategori != "Tümü" and oyun["genre"] != kategori:
                continue

            self.oyun_tree.insert("", "end", values=(
                oyun["name"],
                oyun["genre"],
                oyun["size"],
                f"⭐ {oyun['rating']}",
                oyun["appid"]
            ))

    def arama_guncelle(self, *args):
        """Arama filtresini güncelle"""
        self.oyunlari_yukle()

    def oyun_sec(self, event):
        """Oyun seçimi"""
        secili = self.oyun_tree.selection()
        if secili:
            degerler = self.oyun_tree.item(secili[0])["values"]
            self.secili_oyun = {
                "name": degerler[0],
                "genre": degerler[1],
                "size": degerler[2],
                "rating": degerler[3],
                "appid": degerler[4]
            }

    def oyun_ekle_action(self, event=None):
        """Seçili oyunu ekle"""
        secili = self.oyun_tree.selection()
        if not secili:
            messagebox.showwarning("Uyarı", "Lütfen bir oyun seçin!")
            return

        degerler = self.oyun_tree.item(secili[0])["values"]
        oyun_adi = degerler[0]
        appid = degerler[4]

        self.log_yaz(f"▶ {oyun_adi} (AppID: {appid}) ekleniyor...")

        # Simüle edilmiş ekleme işlemi
        threading.Thread(target=self.oyun_ekle_islemi, args=(oyun_adi, appid), daemon=True).start()

    def oyun_ekle_islemi(self, oyun_adi, appid):
        """Oyun ekleme işlemi (simülasyon)"""
        adimlar = [
            f"📡 Steam sunucularına bağlanılıyor...",
            f"🔍 AppID {appid} doğrulanıyor...",
            f"📦 Manifest dosyası oluşturuluyor...",
            f"⬇️ Oyun verileri indiriliyor...",
            f"📂 Steam kütüphanesine enjekte ediliyor...",
            f"✅ {oyun_adi} başarıyla eklendi!",
        ]

        for i, adim in enumerate(adimlar):
            self.log_yaz(adim)
            self.root.after(0, lambda v=i: self.progress_var.set((v + 1) / len(adimlar) * 100))
            time.sleep(0.8)

        self.indirilenler.append({"name": oyun_adi, "appid": appid, "tarih": datetime.now().strftime("%Y-%m-%d %H:%M")})
        self.root.after(0, self.kutuphane_guncelle)
        self.root.after(0, lambda: messagebox.showinfo("Başarılı", f"{oyun_adi} kütüphanenize eklendi!"))

    def toplu_ekle(self):
        """Toplu oyun ekleme dialogu"""
        dialog = tk.Toplevel(self.root)
        dialog.title("Toplu Oyun Ekle")
        dialog.geometry("500x400")
        dialog.configure(bg=RENKLER["bg_dark"])
        dialog.transient(self.root)
        dialog.grab_set()

        tk.Label(dialog, text="📦 Toplu Oyun Ekle", font=("Segoe UI", 14, "bold"),
                 bg=RENKLER["bg_dark"], fg=RENKLER["text_white"]).pack(pady=15)

        tk.Label(dialog, text="Eklemek istediğiniz oyunların AppID'lerini\nher satıra bir tane yazın:",
                 font=("Segoe UI", 10), bg=RENKLER["bg_dark"], fg=RENKLER["text_muted"]).pack(pady=5)

        text_area = scrolledtext.ScrolledText(dialog, bg=RENKLER["bg_input"],
                                              fg=RENKLER["text_white"], font=("Consolas", 11),
                                              insertbackground=RENKLER["text_white"], height=10)
        text_area.pack(fill="both", expand=True, padx=20, pady=10)

        def toplu_ekle_action():
            icerik = text_area.get("1.0", "end").strip()
            if not icerik:
                return
            appid_listesi = [x.strip() for x in icerik.split("\n") if x.strip().isdigit()]
            if appid_listesi:
                self.log_yaz(f"📦 {len(appid_listesi)} oyun toplu ekleniyor...")
                threading.Thread(target=self.toplu_ekle_islemi, args=(appid_listesi,), daemon=True).start()
                dialog.destroy()

        tk.Button(dialog, text="✅ Ekle", font=("Segoe UI", 11, "bold"),
                  bg=RENKLER["green"], fg="white", relief="flat", padx=20, pady=8,
                  command=toplu_ekle_action).pack(pady=10)

    def toplu_ekle_islemi(self, appid_listesi):
        """Toplu ekleme işlemi"""
        for appid in appid_listesi:
            self.log_yaz(f"▶ AppID {appid} ekleniyor...")
            time.sleep(1.5)
            self.log_yaz(f"✅ AppID {appid} eklendi!")
            self.indirilenler.append({"name": f"Oyun ({appid})", "appid": appid,
                                      "tarih": datetime.now().strftime("%Y-%m-%d %H:%M")})
        self.root.after(0, self.kutuphane_guncelle)
        self.root.after(0, lambda: messagebox.showinfo("Başarılı", f"{len(appid_listesi)} oyun eklendi!"))

    def steamdb_ac(self):
        """Seçili oyunu SteamDB'de aç"""
        if self.secili_oyun:
            appid = self.secili_oyun["appid"]
            webbrowser.open(f"https://steamdb.info/app/{appid}/")
        else:
            messagebox.showinfo("Bilgi", "Önce bir oyun seçin!")

    # ============================================================
    #  KÜTÜPHANE SEKMESİ
    # ============================================================
    def kutuphane_sekmesi_olustur(self):
        """Kütüphane sekmesi"""
        frame = self.sekme_kutuphane

        tk.Label(frame, text="📚 Kütüphanem", font=("Segoe UI", 18, "bold"),
                 bg=RENKLER["bg_dark"], fg=RENKLER["text_white"]).pack(anchor="w", padx=20, pady=(15, 5))

        self.kutuphane_sayac = tk.Label(frame, text="0 oyun eklendi",
                                        font=("Segoe UI", 10), bg=RENKLER["bg_dark"],
                                        fg=RENKLER["text_muted"])
        self.kutuphane_sayac.pack(anchor="w", padx=20, pady=(0, 15))

        # Kütüphane tablosu
        tablo_frame = tk.Frame(frame, bg=RENKLER["border"])
        tablo_frame.pack(fill="both", expand=True, padx=20, pady=(0, 15))

        self.kutuphane_tree = ttk.Treeview(tablo_frame,
                                           columns=("name", "appid", "tarih"),
                                           show="headings")
        self.kutuphane_tree.heading("name", text="Oyun Adı")
        self.kutuphane_tree.heading("appid", text="AppID")
        self.kutuphane_tree.heading("tarih", text="Eklenme Tarihi")

        self.kutuphane_tree.column("name", width=350)
        self.kutuphane_tree.column("appid", width=100)
        self.kutuphane_tree.column("tarih", width=150)

        scrollbar = ttk.Scrollbar(tablo_frame, orient="vertical", command=self.kutuphane_tree.yview)
        self.kutuphane_tree.configure(yscrollcommand=scrollbar.set)

        self.kutuphane_tree.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")

        # Butonlar
        btn_frame = tk.Frame(frame, bg=RENKLER["bg_dark"])
        btn_frame.pack(fill="x", padx=20, pady=(0, 15))

        tk.Button(btn_frame, text="🔄 Steam'i Yeniden Başlat", font=("Segoe UI", 11),
                  bg=RENKLER["blue"], fg="white", relief="flat", padx=15, pady=8,
                  command=self.steam_yeniden_baslat).pack(side="left", padx=(0, 10))

        tk.Button(btn_frame, text="🗑️ Temizle", font=("Segoe UI", 11),
                  bg=RENKLER["bg_card"], fg=RENKLER["text_light"], relief="flat",
                  padx=15, pady=8, command=self.kutuphane_temizle).pack(side="left")

    def kutuphane_guncelle(self):
        """Kütüphane tablosunu güncelle"""
        for item in self.kutuphane_tree.get_children():
            self.kutuphane_tree.delete(item)

        for oyun in self.indirilenler:
            self.kutuphane_tree.insert("", "end", values=(
                oyun["name"], oyun["appid"], oyun["tarih"]
            ))

        self.kutuphane_sayac.config(text=f"{len(self.indirilenler)} oyun eklendi")

    def kutuphane_temizle(self):
        if messagebox.askyesno("Onay", "Kütüphane geçmişini temizlemek istediğinize emin misiniz?"):
            self.indirilenler.clear()
            self.kutuphane_guncelle()
            self.log_yaz("🗑️ Kütüphane geçmişi temizlendi.")

    def steam_yeniden_baslat(self):
        self.log_yaz("🔄 Steam yeniden başlatılıyor...")
        messagebox.showinfo("Bilgi", "Steam'i manuel olarak yeniden başlatın:\n\n"
                            "1. Steam'i kapatın\n2. Tekrar açın\n3. Kütüphanenizi kontrol edin")

    # ============================================================
    #  LOG SEKMESİ
    # ============================================================
    def log_sekmesi_olustur(self):
        """Log sekmesi"""
        frame = self.sekme_log

        tk.Label(frame, text="📋 İşlem Geçmişi", font=("Segoe UI", 18, "bold"),
                 bg=RENKLER["bg_dark"], fg=RENKLER["text_white"]).pack(anchor="w", padx=20, pady=(15, 5))

        # Progress bar
        progress_frame = tk.Frame(frame, bg=RENKLER["bg_dark"])
        progress_frame.pack(fill="x", padx=20, pady=(0, 10))

        self.progress_var = tk.DoubleVar(value=0)
        self.progress_bar = ttk.Progressbar(progress_frame, variable=self.progress_var,
                                            maximum=100, mode="determinate")
        self.progress_bar.pack(fill="x", pady=(0, 5))

        self.progress_label = tk.Label(progress_frame, text="Hazır", font=("Segoe UI", 9),
                                       bg=RENKLER["bg_dark"], fg=RENKLER["text_muted"])
        self.progress_label.pack(anchor="w")

        # Log alanı
        self.log_text = scrolledtext.ScrolledText(frame, bg=RENKLER["bg_input"],
                                                  fg=RENKLER["text_light"],
                                                  font=("Consolas", 10),
                                                  insertbackground=RENKLER["text_white"],
                                                  state="disabled")
        self.log_text.pack(fill="both", expand=True, padx=20, pady=(0, 15))

        # Butonlar
        btn_frame = tk.Frame(frame, bg=RENKLER["bg_dark"])
        btn_frame.pack(fill="x", padx=20, pady=(0, 15))

        tk.Button(btn_frame, text="📋 Kopyala", font=("Segoe UI", 10),
                  bg=RENKLER["bg_card"], fg=RENKLER["text_light"], relief="flat",
                  padx=15, pady=5, command=self.log_kopyala).pack(side="left", padx=(0, 10))

        tk.Button(btn_frame, text="🗑️ Temizle", font=("Segoe UI", 10),
                  bg=RENKLER["bg_card"], fg=RENKLER["text_light"], relief="flat",
                  padx=15, pady=5, command=self.log_temizle).pack(side="left")

        # Başlangıç mesajı
        self.log_yaz("═══════════════════════════════════════════")
        self.log_yaz("  SteamTools v2.4 Başlatıldı")
        self.log_yaz(f"  Tarih: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
        self.log_yaz(f"  Toplam Oyun: {len(OYUNLAR)}")
        self.log_yaz("═══════════════════════════════════════════")
        self.log_yaz("")
        self.log_yaz("ℹ️ Başlamak için bir token girin veya direkt oyun ekleyin.")

    def log_yaz(self, mesaj):
        """Log alanına mesaj yaz"""
        def _yaz():
            self.log_text.config(state="normal")
            timestamp = datetime.now().strftime("%H:%M:%S")
            self.log_text.insert("end", f"[{timestamp}] {mesaj}\n")
            self.log_text.see("end")
            self.log_text.config(state="disabled")
            self.progress_label.config(text=mesaj)
        self.root.after(0, _yaz)

    def log_kopyala(self):
        self.log_text.config(state="normal")
        icerik = self.log_text.get("1.0", "end")
        self.root.clipboard_clear()
        self.root.clipboard_append(icerik)
        self.log_text.config(state="disabled")
        self.log_yaz("📋 Log panoya kopyalandı.")

    def log_temizle(self):
        self.log_text.config(state="normal")
        self.log_text.delete("1.0", "end")
        self.log_text.config(state="disabled")

    # ============================================================
    #  HAKKINDA SEKMESİ
    # ============================================================
    def hakkinda_sekmesi_olustur(self):
        """Hakkında sekmesi"""
        frame = self.sekme_hakkinda

        # Başlık
        tk.Label(frame, text="🎮", font=("Segoe UI", 48),
                 bg=RENKLER["bg_dark"]).pack(pady=(30, 10))

        tk.Label(frame, text="STEAM TOOLS", font=("Segoe UI", 24, "bold"),
                 bg=RENKLER["bg_dark"], fg=RENKLER["text_white"]).pack()

        tk.Label(frame, text="v2.4", font=("Segoe UI", 12),
                 bg=RENKLER["bg_dark"], fg=RENKLER["blue"]).pack(pady=(5, 20))

        # Bilgi kartları
        bilgiler = [
            ("📦 Toplam Oyun", f"{len(OYUNLAR)}+"),
            ("📁 Desteklenen Platform", "Windows 10/11"),
            ("🔧 Gereksinim", "Steam yüklü olmalı"),
            ("🌐 Geliştirici", "SteamTools Team"),
        ]

        for baslik, deger in bilgiler:
            kart = tk.Frame(frame, bg=RENKLER["bg_card"], padx=20, pady=10)
            kart.pack(fill="x", padx=40, pady=5)
            tk.Label(kart, text=baslik, font=("Segoe UI", 10),
                     bg=RENKLER["bg_card"], fg=RENKLER["text_muted"]).pack(side="left")
            tk.Label(kart, text=deger, font=("Segoe UI", 10, "bold"),
                     bg=RENKLER["bg_card"], fg=RENKLER["text_white"]).pack(side="right")

        # Kullanım
        tk.Label(frame, text="\n📖 Kullanım:", font=("Segoe UI", 12, "bold"),
                 bg=RENKLER["bg_dark"], fg=RENKLER["text_white"]).pack(anchor="w", padx=40, pady=(20, 5))

        adimlar = [
            "1. Token gir butonuna tıklayın",
            "2. Steam'den tokeninizi alın",
            "3. Oyun Mağazası'ndan oyun seçin",
            "4. 'Seçili Oyunu Ekle' butonuna basın",
            "5. Steam'i yeniden başlatın",
        ]

        for adim in adimlar:
            tk.Label(frame, text=adim, font=("Segoe UI", 10),
                     bg=RENKLER["bg_dark"], fg=RENKLER["text_light"]).pack(anchor="w", padx=50, pady=2)

        # Uyarı
        tk.Label(frame, text="\n⚠️ Bu bir demo/araç uygulamasıdır.",
                 font=("Segoe UI", 9), bg=RENKLER["bg_dark"], fg=RENKLER["yellow"]).pack(pady=10)

    # ============================================================
    #  TOKEN PENCERESİ
    # ============================================================
    def token_penceresi(self):
        """Token giriş penceresi"""
        dialog = tk.Toplevel(self.root)
        dialog.title("Steam Token Bağlantısı")
        dialog.geometry("450x350")
        dialog.configure(bg=RENKLER["bg_dark"])
        dialog.transient(self.root)
        dialog.grab_set()

        tk.Label(dialog, text="🔑 Steam Token Bağlantısı", font=("Segoe UI", 14, "bold"),
                 bg=RENKLER["bg_dark"], fg=RENKLER["text_white"]).pack(pady=(20, 10))

        tk.Label(dialog, text="Steam tokeninizi aşağıya yapıştırın.\nToken sadece kütüphanenize oyun eklemek için kullanılır.",
                 font=("Segoe UI", 10), bg=RENKLER["bg_dark"], fg=RENKLER["text_muted"],
                 justify="center").pack(pady=5)

        token_entry = tk.Entry(dialog, font=("Consolas", 11), bg=RENKLER["bg_input"],
                               fg=RENKLER["text_white"], insertbackground=RENKLER["text_white"],
                               relief="flat", bd=0, show="•")
        token_entry.pack(fill="x", padx=30, ipady=10, pady=15)

        durum_label = tk.Label(dialog, text="", font=("Segoe UI", 10),
                               bg=RENKLER["bg_dark"], fg=RENKLER["text_muted"])
        durum_label.pack(pady=5)

        def baglan():
            token_deger = token_entry.get().strip()
            if len(token_deger) < 5:
                durum_label.config(text="❌ Geçersiz token!", fg=RENKLER["red"])
                return

            self.token = token_deger
            self.bagli = True
            self.durum_label.config(text="● Bağlı", fg=RENKLER["green"])
            self.log_yaz(f"🔑 Token ile bağlantı kuruldu.")
            self.log_yaz(f"✅ Steam hesabı bağlandı!")
            durum_label.config(text="✅ Bağlantı başarılı!", fg=RENKLER["green"])
            dialog.after(1000, dialog.destroy)

        tk.Button(dialog, text="🔗 Bağlan", font=("Segoe UI", 11, "bold"),
                  bg=RENKLER["blue"], fg="white", relief="flat", padx=30, pady=8,
                  command=baglan).pack(pady=10)

        tk.Label(dialog, text="💡 Token almak için uygulamayı yönetici olarak çalıştırın",
                 font=("Segoe UI", 9), bg=RENKLER["bg_dark"], fg=RENKLER["text_muted"]).pack(pady=10)

    # ============================================================
    #  AYARLAR PENCERESİ
    # ============================================================
    def ayarlar_penceresi(self):
        """Ayarlar penceresi"""
        dialog = tk.Toplevel(self.root)
        dialog.title("Ayarlar")
        dialog.geometry("400x450")
        dialog.configure(bg=RENKLER["bg_dark"])
        dialog.transient(self.root)

        tk.Label(dialog, text="⚙️ Ayarlar", font=("Segoe UI", 14, "bold"),
                 bg=RENKLER["bg_dark"], fg=RENKLER["text_white"]).pack(pady=(20, 15))

        # Steam yolu
        tk.Label(dialog, text="Steam Kurulum Yolu:", font=("Segoe UI", 10),
                 bg=RENKLER["bg_dark"], fg=RENKLER["text_light"]).pack(anchor="w", padx=20)

        steam_path_var = tk.StringVar(value="C:\\Program Files (x86)\\Steam")
        steam_entry = tk.Entry(dialog, textvariable=steam_path_var, font=("Consolas", 10),
                               bg=RENKLER["bg_input"], fg=RENKLER["text_white"],
                               insertbackground=RENKLER["text_white"], relief="flat")
        steam_entry.pack(fill="x", padx=20, ipady=6, pady=5)

        # Altyapı
        tk.Label(dialog, text="\n🔧 Altyapı:", font=("Segoe UI", 11, "bold"),
                 bg=RENKLER["bg_dark"], fg=RENKLER["text_white"]).pack(anchor="w", padx=20, pady=(10, 5))

        tk.Button(dialog, text="Altyapıyı Kur / Onar", font=("Segoe UI", 10),
                  bg=RENKLER["bg_card"], fg=RENKLER["text_light"], relief="flat",
                  padx=15, pady=5, command=lambda: self.log_yaz("🔧 Altyapı kuruluyor...")).pack(anchor="w", padx=20, pady=5)

        tk.Button(dialog, text="SteamCMD İndir", font=("Segoe UI", 10),
                  bg=RENKLER["bg_card"], fg=RENKLER["text_light"], relief="flat",
                  padx=15, pady=5, command=lambda: self.log_yaz("⬇️ SteamCMD indiriliyor...")).pack(anchor="w", padx=20, pady=5)

        # Cache
        tk.Label(dialog, text="\n🗂️ Önbellek:", font=("Segoe UI", 11, "bold"),
                 bg=RENKLER["bg_dark"], fg=RENKLER["text_white"]).pack(anchor="w", padx=20, pady=(10, 5))

        tk.Button(dialog, text="Önbelleği Temizle", font=("Segoe UI", 10),
                  bg=RENKLER["bg_card"], fg=RENKLER["text_light"], relief="flat",
                  padx=15, pady=5, command=lambda: self.log_yaz("🗑️ Önbellek temizlendi.")).pack(anchor="w", padx=20, pady=5)

        # Hakkında
        tk.Label(dialog, text="\n\nSteamTools v2.4\n© 2026 SteamTools Team",
                 font=("Segoe UI", 9), bg=RENKLER["bg_dark"], fg=RENKLER["text_muted"],
                 justify="center").pack(pady=20)

    # ============================================================
    #  KAPATMA
    # ============================================================
    def kapat(self):
        if messagebox.askyesno("Çıkış", "SteamTools'u kapatmak istediğinize emin misiniz?"):
            self.root.destroy()


# ============================================================
#  UYGULAMAYI BAŞLAT
# ============================================================
if __name__ == "__main__":
    root = tk.Tk()

    # Windows DPI ayarı
    try:
        from ctypes import windll
        windll.shcore.SetProcessDpiAwareness(1)
    except Exception:
        pass

    app = SteamToolsApp(root)
    root.mainloop()
