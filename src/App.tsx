import { useState, useEffect, useMemo } from 'react';
import { motion, AnimatePresence } from 'framer-motion';
import {
  Search, Download, Gamepad2, Shield, Zap, Star,
  ChevronRight, Menu, X, Monitor, Globe, Users,
  HardDrive, Cpu, Wifi, CheckCircle2, AlertCircle,
  ArrowRight, Sparkles, TrendingUp, Clock, Filter,
  Grid3X3, List, Heart, ExternalLink, Settings
} from 'lucide-react';

// Game data
const GAMES_DATA = [
  { id: 1, name: "Batman: Arkham Asylum", genre: "Aksiyon", rating: 4.8, size: "12.5 GB", appid: 35140, image: "🦇", color: "#1a1a2e" },
  { id: 2, name: "Outlast", genre: "Korku", rating: 4.6, size: "5.2 GB", appid: 238320, image: "👻", color: "#1a0a0a" },
  { id: 3, name: "Mount & Blade: Warband", genre: "RPG", rating: 4.9, size: "1.1 GB", appid: 48720, image: "⚔️", color: "#1a1a0a" },
  { id: 4, name: "Age of History 2", genre: "Strateji", rating: 4.5, size: "0.5 GB", appid: 1094720, image: "🏰", color: "#0a1a0a" },
  { id: 5, name: "Portal 2", genre: "Bulmaca", rating: 4.9, size: "13 GB", appid: 620, image: "🌀", color: "#0a0a1a" },
  { id: 6, name: "Left 4 Dead 2", genre: "Aksiyon", rating: 4.7, size: "13.4 GB", appid: 550, image: "🧟", color: "#1a0a0a" },
  { id: 7, name: "Terraria", genre: "Macera", rating: 4.9, size: "0.8 GB", appid: 105600, image: "🌍", color: "#0a1a1a" },
  { id: 8, name: "Stardew Valley", genre: "Simülasyon", rating: 4.9, size: "0.5 GB", appid: 413150, image: "🌾", color: "#1a1a0a" },
  { id: 9, name: "Hollow Knight", genre: "Metroidvania", rating: 4.8, size: "9.4 GB", appid: 367520, image: "🗡️", color: "#0a0a1a" },
  { id: 10, name: "Celeste", genre: "Platform", rating: 4.7, size: "1.2 GB", appid: 504230, image: "🏔️", color: "#1a0a1a" },
  { id: 11, name: "Undertale", genre: "RPG", rating: 4.8, size: "0.2 GB", appid: 391540, image: "❤️", color: "#0a0a0a" },
  { id: 12, name: "Cuphead", genre: "Aksiyon", rating: 4.6, size: "3.5 GB", appid: 268910, image: "☕", color: "#1a0a0a" },
  { id: 13, name: "Dead Cells", genre: "Roguelike", rating: 4.7, size: "1.5 GB", appid: 588650, image: "💀", color: "#0a1a0a" },
  { id: 14, name: "Hades", genre: "Roguelike", rating: 4.9, size: "15 GB", appid: 1145360, image: "🔥", color: "#1a0a0a" },
  { id: 15, name: "Slay the Spire", genre: "Kart", rating: 4.8, size: "1.5 GB", appid: 646570, image: "🃏", color: "#1a1a0a" },
  { id: 16, name: "Factorio", genre: "Simülasyon", rating: 4.9, size: "1.2 GB", appid: 427520, image: "🏭", color: "#0a0a1a" },
  { id: 17, name: "RimWorld", genre: "Simülasyon", rating: 4.8, size: "0.9 GB", appid: 294100, image: "🌐", color: "#0a1a0a" },
  { id: 18, name: "Dark Souls III", genre: "RPG", rating: 4.7, size: "25 GB", appid: 374320, image: "🗡️", color: "#0a0a0a" },
  { id: 19, name: "Sekiro: Shadows Die Twice", genre: "Aksiyon", rating: 4.8, size: "25 GB", appid: 814380, image: "🥷", color: "#1a0a0a" },
  { id: 20, name: "Elden Ring", genre: "RPG", rating: 4.9, size: "50 GB", appid: 1245620, image: "💍", color: "#1a1a0a" },
  { id: 21, name: "Cyberpunk 2077", genre: "RPG", rating: 4.3, size: "70 GB", appid: 1091500, image: "🌆", color: "#1a0a1a" },
  { id: 22, name: "Red Dead Redemption 2", genre: "Aksiyon", rating: 4.8, size: "120 GB", appid: 1174180, image: "🤠", color: "#1a0a0a" },
  { id: 23, name: "The Witcher 3", genre: "RPG", rating: 4.9, size: "50 GB", appid: 292030, image: "🐺", color: "#0a1a0a" },
  { id: 24, name: "GTA V", genre: "Aksiyon", rating: 4.6, size: "95 GB", appid: 271590, image: "🚗", color: "#0a0a1a" },
];

const GENRES = ["Tümü", "Aksiyon", "RPG", "Korku", "Strateji", "Bulmaca", "Macera", "Simülasyon", "Platform", "Metroidvania", "Roguelike", "Kart"];

function App() {
  const [currentPage, setCurrentPage] = useState<'home' | 'games' | 'download'>('home');
  const [searchQuery, setSearchQuery] = useState('');
  const [selectedGenre, setSelectedGenre] = useState('Tümü');
  const [mobileMenuOpen, setMobileMenuOpen] = useState(false);
  const [downloadingGame, setDownloadingGame] = useState<number | null>(null);
  const [viewMode, setViewMode] = useState<'grid' | 'list'>('grid');
  const [showTokenModal, setShowTokenModal] = useState(false);
  const [token, setToken] = useState('');
  const [isConnected, setIsConnected] = useState(false);

  const filteredGames = useMemo(() => {
    return GAMES_DATA.filter(game => {
      const matchesSearch = game.name.toLowerCase().includes(searchQuery.toLowerCase());
      const matchesGenre = selectedGenre === 'Tümü' || game.genre === selectedGenre;
      return matchesSearch && matchesGenre;
    });
  }, [searchQuery, selectedGenre]);

  const handleDownload = (gameId: number) => {
    setDownloadingGame(gameId);
    setTimeout(() => {
      setDownloadingGame(null);
    }, 3000);
  };

  const handleTokenSubmit = () => {
    if (token.length > 0) {
      setIsConnected(true);
      setShowTokenModal(false);
      setCurrentPage('games');
    }
  };

  return (
    <div className="min-h-screen bg-steam-dark">
      {/* Navbar */}
      <nav className="fixed top-0 left-0 right-0 z-50 glass-effect">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
          <div className="flex items-center justify-between h-16">
            <div className="flex items-center gap-2 cursor-pointer" onClick={() => setCurrentPage('home')}>
              <div className="w-8 h-8 bg-gradient-to-br from-steam-blue to-steam-purple rounded-lg flex items-center justify-center">
                <Gamepad2 size={18} className="text-white" />
              </div>
              <span className="text-xl font-bold text-white">
                STEAM<span className="text-steam-blue">TOOLS</span>
              </span>
            </div>

            <div className="hidden md:flex items-center gap-6">
              <button
                onClick={() => setCurrentPage('home')}
                className={`text-sm font-medium transition-colors ${currentPage === 'home' ? 'text-steam-blue' : 'text-steam-text hover:text-white'}`}
              >
                Ana Sayfa
              </button>
              <button
                onClick={() => setCurrentPage('games')}
                className={`text-sm font-medium transition-colors ${currentPage === 'games' ? 'text-steam-blue' : 'text-steam-text hover:text-white'}`}
              >
                Oyunlar
              </button>
              <button
                onClick={() => setCurrentPage('download')}
                className={`text-sm font-medium transition-colors ${currentPage === 'download' ? 'text-steam-blue' : 'text-steam-text hover:text-white'}`}
              >
                İndir
              </button>
              <button
                onClick={() => setShowTokenModal(true)}
                className="px-4 py-2 bg-gradient-to-r from-steam-blue to-steam-purple rounded-lg text-white text-sm font-medium hover:opacity-90 transition-opacity"
              >
                Bağlan
              </button>
            </div>

            <button className="md:hidden text-white" onClick={() => setMobileMenuOpen(!mobileMenuOpen)}>
              {mobileMenuOpen ? <X size={24} /> : <Menu size={24} />}
            </button>
          </div>
        </div>

        {/* Mobile Menu */}
        <AnimatePresence>
          {mobileMenuOpen && (
            <motion.div
              initial={{ opacity: 0, height: 0 }}
              animate={{ opacity: 1, height: 'auto' }}
              exit={{ opacity: 0, height: 0 }}
              className="md:hidden glass-effect border-t border-steam-border"
            >
              <div className="px-4 py-4 space-y-3">
                <button onClick={() => { setCurrentPage('home'); setMobileMenuOpen(false); }} className="block w-full text-left text-steam-text hover:text-white py-2">Ana Sayfa</button>
                <button onClick={() => { setCurrentPage('games'); setMobileMenuOpen(false); }} className="block w-full text-left text-steam-text hover:text-white py-2">Oyunlar</button>
                <button onClick={() => { setCurrentPage('download'); setMobileMenuOpen(false); }} className="block w-full text-left text-steam-text hover:text-white py-2">İndir</button>
                <button onClick={() => { setShowTokenModal(true); setMobileMenuOpen(false); }} className="block w-full text-left text-steam-blue py-2">Bağlan</button>
              </div>
            </motion.div>
          )}
        </AnimatePresence>
      </nav>

      {/* Main Content */}
      <main className="pt-16">
        <AnimatePresence mode="wait">
          {currentPage === 'home' && <HomePage key="home" setCurrentPage={setCurrentPage} />}
          {currentPage === 'games' && (
            <GamesPage
              key="games"
              games={filteredGames}
              searchQuery={searchQuery}
              setSearchQuery={setSearchQuery}
              selectedGenre={selectedGenre}
              setSelectedGenre={setSelectedGenre}
              viewMode={viewMode}
              setViewMode={setViewMode}
              downloadingGame={downloadingGame}
              handleDownload={handleDownload}
            />
          )}
          {currentPage === 'download' && <DownloadPage key="download" />}
        </AnimatePresence>
      </main>

      {/* Token Modal */}
      <AnimatePresence>
        {showTokenModal && (
          <motion.div
            initial={{ opacity: 0 }}
            animate={{ opacity: 1 }}
            exit={{ opacity: 0 }}
            className="fixed inset-0 z-[100] flex items-center justify-center p-4 bg-black/70 backdrop-blur-sm"
            onClick={() => setShowTokenModal(false)}
          >
            <motion.div
              initial={{ scale: 0.9, opacity: 0 }}
              animate={{ scale: 1, opacity: 1 }}
              exit={{ scale: 0.9, opacity: 0 }}
              className="w-full max-w-md bg-steam-card border border-steam-border rounded-2xl p-6"
              onClick={e => e.stopPropagation()}
            >
              <div className="flex items-center justify-between mb-6">
                <h3 className="text-xl font-bold text-white">Steam Bağlantısı</h3>
                <button onClick={() => setShowTokenModal(false)} className="text-steam-muted hover:text-white">
                  <X size={20} />
                </button>
              </div>

              {isConnected ? (
                <div className="text-center py-4">
                  <CheckCircle2 size={48} className="text-steam-green mx-auto mb-4" />
                  <p className="text-steam-green font-medium">Bağlantı başarılı!</p>
                  <p className="text-steam-muted text-sm mt-2">Steam hesabınız bağlandı.</p>
                </div>
              ) : (
                <>
                  <p className="text-steam-muted text-sm mb-4">
                    Steam tokeninizi girerek hesabınızı bağlayın. Token almak için uygulamayı indirin.
                  </p>
                  <input
                    type="text"
                    value={token}
                    onChange={e => setToken(e.target.value)}
                    placeholder="Tokeninizi buraya yapıştırın..."
                    className="w-full px-4 py-3 bg-steam-dark border border-steam-border rounded-xl text-white placeholder-steam-muted focus:outline-none focus:border-steam-blue transition-colors"
                  />
                  <button
                    onClick={handleTokenSubmit}
                    className="w-full mt-4 px-4 py-3 bg-gradient-to-r from-steam-blue to-steam-purple rounded-xl text-white font-medium hover:opacity-90 transition-opacity"
                  >
                    Bağlan
                  </button>
                  <div className="mt-4 p-3 bg-steam-dark/50 rounded-lg border border-steam-border">
                    <div className="flex items-start gap-2">
                      <AlertCircle size={16} className="text-steam-blue mt-0.5 flex-shrink-0" />
                      <p className="text-xs text-steam-muted">
                        Token güvenlidir ve sadece Steam kütüphanenize oyun eklemek için kullanılır.
                      </p>
                    </div>
                  </div>
                </>
              )}
            </motion.div>
          </motion.div>
        )}
      </AnimatePresence>

      {/* Footer */}
      <footer className="border-t border-steam-border mt-20">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-12">
          <div className="grid grid-cols-1 md:grid-cols-4 gap-8">
            <div className="col-span-1 md:col-span-2">
              <div className="flex items-center gap-2 mb-4">
                <div className="w-8 h-8 bg-gradient-to-br from-steam-blue to-steam-purple rounded-lg flex items-center justify-center">
                  <Gamepad2 size={18} className="text-white" />
                </div>
                <span className="text-xl font-bold text-white">STEAM<span className="text-steam-blue">TOOLS</span></span>
              </div>
              <p className="text-steam-muted text-sm max-w-md">
                Steam kütüphanenize binlerce ücretsiz oyun ekleyin. 58.000+ oyun arşivi ile en geniş koleksiyon.
              </p>
            </div>
            <div>
              <h4 className="text-white font-medium mb-4">Hızlı Bağlantılar</h4>
              <ul className="space-y-2 text-sm text-steam-muted">
                <li><button onClick={() => setCurrentPage('home')} className="hover:text-white transition-colors">Ana Sayfa</button></li>
                <li><button onClick={() => setCurrentPage('games')} className="hover:text-white transition-colors">Oyunlar</button></li>
                <li><button onClick={() => setCurrentPage('download')} className="hover:text-white transition-colors">İndir</button></li>
              </ul>
            </div>
            <div>
              <h4 className="text-white font-medium mb-4">İletişim</h4>
              <ul className="space-y-2 text-sm text-steam-muted">
                <li className="flex items-center gap-2"><Globe size={14} /> Discord</li>
                <li className="flex items-center gap-2"><Users size={14} /> Topluluk</li>
                <li className="flex items-center gap-2"><ExternalLink size={14} /> Destek</li>
              </ul>
            </div>
          </div>
          <div className="border-t border-steam-border mt-8 pt-8 text-center text-steam-muted text-sm">
            © 2026 SteamTools. Tüm hakları saklıdır.
          </div>
        </div>
      </footer>
    </div>
  );
}

// Home Page Component
function HomePage({ setCurrentPage }: { setCurrentPage: (page: 'home' | 'games' | 'download') => void }) {
  return (
    <motion.div
      initial={{ opacity: 0 }}
      animate={{ opacity: 1 }}
      exit={{ opacity: 0 }}
    >
      {/* Hero Section */}
      <section className="relative min-h-[90vh] flex items-center justify-center overflow-hidden">
        {/* Background Effects */}
        <div className="absolute inset-0">
          <div className="absolute top-1/4 left-1/4 w-96 h-96 bg-steam-blue/10 rounded-full blur-3xl"></div>
          <div className="absolute bottom-1/4 right-1/4 w-96 h-96 bg-steam-purple/10 rounded-full blur-3xl"></div>
          <div className="absolute top-1/2 left-1/2 -translate-x-1/2 -translate-y-1/2 w-[600px] h-[600px] bg-steam-accent/5 rounded-full blur-3xl"></div>
        </div>

        {/* Grid Pattern */}
        <div className="absolute inset-0 opacity-[0.03]" style={{
          backgroundImage: 'linear-gradient(rgba(26,159,255,0.5) 1px, transparent 1px), linear-gradient(90deg, rgba(26,159,255,0.5) 1px, transparent 1px)',
          backgroundSize: '50px 50px'
        }}></div>

        <div className="relative z-10 max-w-5xl mx-auto px-4 text-center">
          <motion.div
            initial={{ y: 30, opacity: 0 }}
            animate={{ y: 0, opacity: 1 }}
            transition={{ delay: 0.2 }}
          >
            <div className="inline-flex items-center gap-2 px-4 py-2 bg-steam-blue/10 border border-steam-blue/20 rounded-full text-steam-blue text-sm mb-8">
              <Sparkles size={14} />
              <span>58.000+ Oyun Mevcut</span>
            </div>
          </motion.div>

          <motion.h1
            initial={{ y: 30, opacity: 0 }}
            animate={{ y: 0, opacity: 1 }}
            transition={{ delay: 0.3 }}
            className="text-5xl sm:text-6xl lg:text-7xl font-bold text-white mb-6 leading-tight"
          >
            Steam Kütüphanene
            <br />
            <span className="bg-gradient-to-r from-steam-blue via-steam-accent to-steam-purple bg-clip-text text-transparent">
              Bedava Oyun Ekle
            </span>
          </motion.h1>

          <motion.p
            initial={{ y: 30, opacity: 0 }}
            animate={{ y: 0, opacity: 1 }}
            transition={{ delay: 0.4 }}
            className="text-lg sm:text-xl text-steam-muted max-w-2xl mx-auto mb-10"
          >
            En geniş oyun arşivi ile Steam kütüphanenize ücretsiz oyunlar ekleyin.
            Hızlı, güvenli ve kolay kullanım.
          </motion.p>

          <motion.div
            initial={{ y: 30, opacity: 0 }}
            animate={{ y: 0, opacity: 1 }}
            transition={{ delay: 0.5 }}
            className="flex flex-col sm:flex-row items-center justify-center gap-4"
          >
            <button
              onClick={() => setCurrentPage('games')}
              className="px-8 py-4 bg-gradient-to-r from-steam-blue to-steam-blue-dark rounded-xl text-white font-semibold text-lg hover:shadow-lg hover:shadow-steam-blue/25 transition-all flex items-center gap-2"
            >
              <Gamepad2 size={20} />
              Oyunları Keşfet
            </button>
            <button
              onClick={() => setCurrentPage('download')}
              className="px-8 py-4 border border-steam-border rounded-xl text-white font-semibold text-lg hover:bg-steam-card transition-all flex items-center gap-2"
            >
              <Download size={20} />
              Uygulamayı İndir
            </button>
          </motion.div>

          {/* Stats */}
          <motion.div
            initial={{ y: 30, opacity: 0 }}
            animate={{ y: 0, opacity: 1 }}
            transition={{ delay: 0.7 }}
            className="mt-16 grid grid-cols-2 sm:grid-cols-4 gap-6"
          >
            {[
              { value: "58K+", label: "Oyun", icon: Gamepad2 },
              { value: "150K+", label: "Kullanıcı", icon: Users },
              { value: "99.9%", label: "Çalışma Oranı", icon: Zap },
              { value: "7/24", label: "Destek", icon: Shield },
            ].map((stat, i) => (
              <div key={i} className="text-center">
                <stat.icon size={20} className="text-steam-blue mx-auto mb-2" />
                <div className="text-2xl font-bold text-white">{stat.value}</div>
                <div className="text-sm text-steam-muted">{stat.label}</div>
              </div>
            ))}
          </motion.div>
        </div>
      </section>

      {/* Features Section */}
      <section className="py-20 px-4">
        <div className="max-w-7xl mx-auto">
          <motion.div
            initial={{ y: 20, opacity: 0 }}
            whileInView={{ y: 0, opacity: 1 }}
            viewport={{ once: true }}
            className="text-center mb-16"
          >
            <h2 className="text-3xl sm:text-4xl font-bold text-white mb-4">Neden SteamTools?</h2>
            <p className="text-steam-muted max-w-xl mx-auto">En iyi deneyimi sunmak için tasarlandı</p>
          </motion.div>

          <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
            {[
              { icon: HardDrive, title: "58.000+ Oyun", desc: "Dev oyun arşivi ile istediğiniz her oyunu bulun", color: "from-steam-blue to-cyan-500" },
              { icon: Zap, title: "Hızlı Kurulum", desc: "Tek tıkla oyun ekleme, bekleme yok", color: "from-steam-purple to-pink-500" },
              { icon: Shield, title: "Güvenli", desc: "Hesabınız güvende, token sistemi ile koruma", color: "from-steam-green to-emerald-500" },
              { icon: Monitor, title: "Kolay Kullanım", desc: "Sezgisel arayüz, herkes kullanabilir", color: "from-orange-500 to-yellow-500" },
              { icon: Wifi, title: "Steam Cloud", desc: "Oyun kayıtlarınız senkronize edilir", color: "from-steam-accent to-blue-500" },
              { icon: Cpu, title: "Düşük Kaynak", desc: "Sisteminizi yormadan çalışır", color: "from-red-500 to-pink-500" },
            ].map((feature, i) => (
              <motion.div
                key={i}
                initial={{ y: 20, opacity: 0 }}
                whileInView={{ y: 0, opacity: 1 }}
                viewport={{ once: true }}
                transition={{ delay: i * 0.1 }}
                className="group p-6 bg-steam-card border border-steam-border rounded-2xl hover:border-steam-blue/30 transition-all"
              >
                <div className={`w-12 h-12 rounded-xl bg-gradient-to-br ${feature.color} flex items-center justify-center mb-4 group-hover:scale-110 transition-transform`}>
                  <feature.icon size={22} className="text-white" />
                </div>
                <h3 className="text-lg font-semibold text-white mb-2">{feature.title}</h3>
                <p className="text-steam-muted text-sm">{feature.desc}</p>
              </motion.div>
            ))}
          </div>
        </div>
      </section>

      {/* How it Works */}
      <section className="py-20 px-4 bg-steam-darker/50">
        <div className="max-w-5xl mx-auto">
          <motion.div
            initial={{ y: 20, opacity: 0 }}
            whileInView={{ y: 0, opacity: 1 }}
            viewport={{ once: true }}
            className="text-center mb-16"
          >
            <h2 className="text-3xl sm:text-4xl font-bold text-white mb-4">Nasıl Çalışır?</h2>
            <p className="text-steam-muted">3 kolay adımda başlayın</p>
          </motion.div>

          <div className="grid grid-cols-1 md:grid-cols-3 gap-8">
            {[
              { step: "01", title: "Uygulamayı İndir", desc: "SteamTools uygulamasını bilgisayarınıza indirin ve kurun", icon: Download },
              { step: "02", title: "Token ile Bağlan", desc: "Tokeninizi girerek Steam hesabınızı bağlayın", icon: Shield },
              { step: "03", title: "Oyun Ekle", desc: "İstediğiniz oyunu seçin ve kütüphanenize ekleyin", icon: Gamepad2 },
            ].map((item, i) => (
              <motion.div
                key={i}
                initial={{ y: 20, opacity: 0 }}
                whileInView={{ y: 0, opacity: 1 }}
                viewport={{ once: true }}
                transition={{ delay: i * 0.2 }}
                className="relative text-center"
              >
                <div className="text-6xl font-bold text-steam-blue/10 mb-4">{item.step}</div>
                <div className="w-16 h-16 bg-gradient-to-br from-steam-blue to-steam-purple rounded-2xl flex items-center justify-center mx-auto mb-4">
                  <item.icon size={28} className="text-white" />
                </div>
                <h3 className="text-xl font-semibold text-white mb-2">{item.title}</h3>
                <p className="text-steam-muted text-sm">{item.desc}</p>
                {i < 2 && (
                  <ChevronRight size={24} className="hidden md:block absolute top-1/2 -right-4 text-steam-blue/30 -translate-y-1/2" />
                )}
              </motion.div>
            ))}
          </div>
        </div>
      </section>

      {/* Popular Games Preview */}
      <section className="py-20 px-4">
        <div className="max-w-7xl mx-auto">
          <motion.div
            initial={{ y: 20, opacity: 0 }}
            whileInView={{ y: 0, opacity: 1 }}
            viewport={{ once: true }}
            className="flex items-center justify-between mb-10"
          >
            <div>
              <h2 className="text-3xl font-bold text-white mb-2">Popüler Oyunlar</h2>
              <p className="text-steam-muted">En çok eklenen oyunlar</p>
            </div>
            <button
              onClick={() => setCurrentPage('games')}
              className="hidden sm:flex items-center gap-2 text-steam-blue hover:text-steam-accent transition-colors"
            >
              Tümünü Gör <ArrowRight size={16} />
            </button>
          </motion.div>

          <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-4">
            {GAMES_DATA.slice(0, 8).map((game, i) => (
              <motion.div
                key={game.id}
                initial={{ y: 20, opacity: 0 }}
                whileInView={{ y: 0, opacity: 1 }}
                viewport={{ once: true }}
                transition={{ delay: i * 0.05 }}
                className="game-card group relative bg-steam-card border border-steam-border rounded-xl overflow-hidden hover:border-steam-blue/30 transition-all cursor-pointer"
                onClick={() => setCurrentPage('games')}
              >
                <div className="relative h-32 flex items-center justify-center overflow-hidden" style={{ background: game.color }}>
                  <span className="game-image text-5xl transition-transform duration-300">{game.image}</span>
                  <div className="game-overlay absolute inset-0 bg-black/60 opacity-0 transition-opacity flex items-center justify-center">
                    <Download size={24} className="text-white" />
                  </div>
                </div>
                <div className="p-4">
                  <h3 className="text-sm font-medium text-white truncate">{game.name}</h3>
                  <div className="flex items-center justify-between mt-2">
                    <span className="text-xs text-steam-muted">{game.genre}</span>
                    <div className="flex items-center gap-1">
                      <Star size={12} className="text-yellow-500 fill-yellow-500" />
                      <span className="text-xs text-steam-text">{game.rating}</span>
                    </div>
                  </div>
                </div>
              </motion.div>
            ))}
          </div>
        </div>
      </section>

      {/* CTA Section */}
      <section className="py-20 px-4">
        <div className="max-w-4xl mx-auto">
          <motion.div
            initial={{ y: 20, opacity: 0 }}
            whileInView={{ y: 0, opacity: 1 }}
            viewport={{ once: true }}
            className="relative overflow-hidden rounded-3xl p-10 sm:p-16 text-center"
            style={{ background: 'linear-gradient(135deg, #0d1b2a, #1b2838, #0d1b2a)' }}
          >
            <div className="absolute inset-0 opacity-20">
              <div className="absolute top-0 left-0 w-64 h-64 bg-steam-blue rounded-full blur-3xl"></div>
              <div className="absolute bottom-0 right-0 w-64 h-64 bg-steam-purple rounded-full blur-3xl"></div>
            </div>
            <div className="relative z-10">
              <h2 className="text-3xl sm:text-4xl font-bold text-white mb-4">Hemen Başla!</h2>
              <p className="text-steam-muted mb-8 max-w-lg mx-auto">
                Binlerce ücretsiz oyun seni bekliyor. Uygulamayı indir ve Steam kütüphaneni genişlet.
              </p>
              <button
                onClick={() => setCurrentPage('download')}
                className="px-8 py-4 bg-gradient-to-r from-steam-blue to-steam-purple rounded-xl text-white font-semibold text-lg hover:shadow-lg hover:shadow-steam-blue/25 transition-all inline-flex items-center gap-2"
              >
                <Download size={20} />
                Ücretsiz İndir
              </button>
            </div>
          </motion.div>
        </div>
      </section>
    </motion.div>
  );
}

// Games Page Component
function GamesPage({
  games, searchQuery, setSearchQuery, selectedGenre, setSelectedGenre,
  viewMode, setViewMode, downloadingGame, handleDownload
}: {
  games: typeof GAMES_DATA;
  searchQuery: string;
  setSearchQuery: (q: string) => void;
  selectedGenre: string;
  setSelectedGenre: (g: string) => void;
  viewMode: 'grid' | 'list';
  setViewMode: (v: 'grid' | 'list') => void;
  downloadingGame: number | null;
  handleDownload: (id: number) => void;
}) {
  return (
    <motion.div
      initial={{ opacity: 0 }}
      animate={{ opacity: 1 }}
      exit={{ opacity: 0 }}
      className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-8"
    >
      {/* Header */}
      <div className="mb-8">
        <h1 className="text-3xl font-bold text-white mb-2">Oyun Kütüphanesi</h1>
        <p className="text-steam-muted">58.000+ oyun arasından seçim yapın</p>
      </div>

      {/* Search & Filters */}
      <div className="mb-6 space-y-4">
        <div className="flex flex-col sm:flex-row gap-4">
          <div className="relative flex-1">
            <Search size={18} className="absolute left-4 top-1/2 -translate-y-1/2 text-steam-muted" />
            <input
              type="text"
              value={searchQuery}
              onChange={e => setSearchQuery(e.target.value)}
              placeholder="Oyun ara..."
              className="w-full pl-11 pr-4 py-3 bg-steam-card border border-steam-border rounded-xl text-white placeholder-steam-muted focus:outline-none focus:border-steam-blue transition-colors"
            />
          </div>
          <div className="flex gap-2">
            <button
              onClick={() => setViewMode('grid')}
              className={`p-3 rounded-xl border transition-colors ${viewMode === 'grid' ? 'bg-steam-blue/10 border-steam-blue text-steam-blue' : 'bg-steam-card border-steam-border text-steam-muted hover:text-white'}`}
            >
              <Grid3X3 size={18} />
            </button>
            <button
              onClick={() => setViewMode('list')}
              className={`p-3 rounded-xl border transition-colors ${viewMode === 'list' ? 'bg-steam-blue/10 border-steam-blue text-steam-blue' : 'bg-steam-card border-steam-border text-steam-muted hover:text-white'}`}
            >
              <List size={18} />
            </button>
          </div>
        </div>

        {/* Genre Filter */}
        <div className="flex flex-wrap gap-2">
          {GENRES.map(genre => (
            <button
              key={genre}
              onClick={() => setSelectedGenre(genre)}
              className={`px-4 py-2 rounded-lg text-sm font-medium transition-all ${
                selectedGenre === genre
                  ? 'bg-steam-blue text-white'
                  : 'bg-steam-card border border-steam-border text-steam-muted hover:text-white hover:border-steam-blue/30'
              }`}
            >
              {genre}
            </button>
          ))}
        </div>
      </div>

      {/* Results Count */}
      <div className="mb-4 text-sm text-steam-muted">
        {games.length} oyun bulundu
      </div>

      {/* Games Grid/List */}
      {viewMode === 'grid' ? (
        <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 xl:grid-cols-4 gap-4">
          {games.map((game, i) => (
            <motion.div
              key={game.id}
              initial={{ y: 20, opacity: 0 }}
              animate={{ y: 0, opacity: 1 }}
              transition={{ delay: i * 0.03 }}
              className="game-card group bg-steam-card border border-steam-border rounded-xl overflow-hidden hover:border-steam-blue/30 transition-all"
            >
              <div className="relative h-36 flex items-center justify-center overflow-hidden" style={{ background: game.color }}>
                <span className="game-image text-6xl transition-transform duration-300">{game.image}</span>
                <div className="game-overlay absolute inset-0 bg-black/60 opacity-0 transition-opacity flex items-center justify-center">
                  <button
                    onClick={() => handleDownload(game.id)}
                    className="px-4 py-2 bg-steam-blue rounded-lg text-white text-sm font-medium flex items-center gap-2 hover:bg-steam-blue-dark transition-colors"
                  >
                    <Download size={14} />
                    {downloadingGame === game.id ? 'Ekleniyor...' : 'Ekle'}
                  </button>
                </div>
                {downloadingGame === game.id && (
                  <div className="absolute bottom-0 left-0 right-0 h-1 bg-steam-dark">
                    <motion.div
                      initial={{ width: '0%' }}
                      animate={{ width: '100%' }}
                      transition={{ duration: 3 }}
                      className="h-full bg-gradient-to-r from-steam-blue to-steam-accent"
                    />
                  </div>
                )}
              </div>
              <div className="p-4">
                <h3 className="text-sm font-medium text-white truncate mb-1">{game.name}</h3>
                <div className="flex items-center justify-between">
                  <span className="text-xs px-2 py-1 bg-steam-dark rounded-md text-steam-muted">{game.genre}</span>
                  <div className="flex items-center gap-2">
                    <span className="text-xs text-steam-muted">{game.size}</span>
                    <div className="flex items-center gap-1">
                      <Star size={12} className="text-yellow-500 fill-yellow-500" />
                      <span className="text-xs text-steam-text">{game.rating}</span>
                    </div>
                  </div>
                </div>
              </div>
            </motion.div>
          ))}
        </div>
      ) : (
        <div className="space-y-2">
          {games.map((game, i) => (
            <motion.div
              key={game.id}
              initial={{ x: -20, opacity: 0 }}
              animate={{ x: 0, opacity: 1 }}
              transition={{ delay: i * 0.03 }}
              className="flex items-center gap-4 p-4 bg-steam-card border border-steam-border rounded-xl hover:border-steam-blue/30 transition-all group"
            >
              <div className="w-14 h-14 rounded-lg flex items-center justify-center flex-shrink-0" style={{ background: game.color }}>
                <span className="text-2xl">{game.image}</span>
              </div>
              <div className="flex-1 min-w-0">
                <h3 className="text-sm font-medium text-white truncate">{game.name}</h3>
                <div className="flex items-center gap-3 mt-1">
                  <span className="text-xs text-steam-muted">{game.genre}</span>
                  <span className="text-xs text-steam-muted">{game.size}</span>
                  <div className="flex items-center gap-1">
                    <Star size={10} className="text-yellow-500 fill-yellow-500" />
                    <span className="text-xs text-steam-text">{game.rating}</span>
                  </div>
                </div>
              </div>
              <button
                onClick={() => handleDownload(game.id)}
                className={`px-4 py-2 rounded-lg text-sm font-medium flex items-center gap-2 transition-all ${
                  downloadingGame === game.id
                    ? 'bg-steam-green/20 text-steam-green'
                    : 'bg-steam-blue/10 text-steam-blue hover:bg-steam-blue hover:text-white'
                }`}
              >
                {downloadingGame === game.id ? (
                  <>
                    <CheckCircle2 size={14} />
                    Eklendi
                  </>
                ) : (
                  <>
                    <Download size={14} />
                    Ekle
                  </>
                )}
              </button>
            </motion.div>
          ))}
        </div>
      )}

      {games.length === 0 && (
        <div className="text-center py-20">
          <Gamepad2 size={48} className="text-steam-muted mx-auto mb-4" />
          <p className="text-steam-muted">Oyun bulunamadı</p>
          <p className="text-sm text-steam-muted mt-2">Farklı bir arama terimi veya kategori deneyin</p>
        </div>
      )}
    </motion.div>
  );
}

// Download Page Component
function DownloadPage() {
  return (
    <motion.div
      initial={{ opacity: 0 }}
      animate={{ opacity: 1 }}
      exit={{ opacity: 0 }}
      className="max-w-4xl mx-auto px-4 sm:px-6 lg:px-8 py-12"
    >
      <div className="text-center mb-12">
        <motion.div
          initial={{ scale: 0.8, opacity: 0 }}
          animate={{ scale: 1, opacity: 1 }}
          className="w-20 h-20 bg-gradient-to-br from-steam-blue to-steam-purple rounded-2xl flex items-center justify-center mx-auto mb-6"
        >
          <Download size={36} className="text-white" />
        </motion.div>
        <h1 className="text-4xl font-bold text-white mb-4">SteamTools İndir</h1>
        <p className="text-steam-muted max-w-lg mx-auto">
          Uygulamayı indirin, tokeninizi girin ve hemen ücretsiz oyun eklemeye başlayın.
        </p>
      </div>

      <div className="grid grid-cols-1 md:grid-cols-2 gap-6 mb-12">
        <motion.div
          initial={{ y: 20, opacity: 0 }}
          animate={{ y: 0, opacity: 1 }}
          transition={{ delay: 0.2 }}
          className="p-6 bg-steam-card border border-steam-border rounded-2xl hover:border-steam-blue/30 transition-all"
        >
          <div className="flex items-center gap-3 mb-4">
            <Monitor size={24} className="text-steam-blue" />
            <h3 className="text-lg font-semibold text-white">Windows</h3>
          </div>
          <p className="text-steam-muted text-sm mb-4">Windows 10/11 (64-bit)</p>
          <div className="flex items-center justify-between">
            <span className="text-xs text-steam-muted">v2.4.1 • 45 MB</span>
            <button className="px-6 py-2.5 bg-gradient-to-r from-steam-blue to-steam-blue-dark rounded-lg text-white text-sm font-medium hover:shadow-lg hover:shadow-steam-blue/25 transition-all flex items-center gap-2">
              <Download size={16} />
              İndir
            </button>
          </div>
        </motion.div>

        <motion.div
          initial={{ y: 20, opacity: 0 }}
          animate={{ y: 0, opacity: 1 }}
          transition={{ delay: 0.3 }}
          className="p-6 bg-steam-card border border-steam-border rounded-2xl opacity-50"
        >
          <div className="flex items-center gap-3 mb-4">
            <Monitor size={24} className="text-steam-muted" />
            <h3 className="text-lg font-semibold text-white">macOS</h3>
          </div>
          <p className="text-steam-muted text-sm mb-4">Yakında...</p>
          <div className="flex items-center justify-between">
            <span className="text-xs text-steam-muted">Beklemede</span>
            <button className="px-6 py-2.5 bg-steam-dark border border-steam-border rounded-lg text-steam-muted text-sm font-medium cursor-not-allowed">
              Yakında
            </button>
          </div>
        </motion.div>
      </div>

      {/* System Requirements */}
      <motion.div
        initial={{ y: 20, opacity: 0 }}
        animate={{ y: 0, opacity: 1 }}
        transition={{ delay: 0.4 }}
        className="p-6 bg-steam-card border border-steam-border rounded-2xl mb-8"
      >
        <h3 className="text-lg font-semibold text-white mb-4 flex items-center gap-2">
          <Cpu size={20} className="text-steam-blue" />
          Sistem Gereksinimleri
        </h3>
        <div className="grid grid-cols-1 sm:grid-cols-2 gap-4">
          {[
            { label: "İşletim Sistemi", value: "Windows 10/11 64-bit" },
            { label: "İşlemci", value: "Intel/AMD Dual Core" },
            { label: "RAM", value: "2 GB minimum" },
            { label: "Depolama", value: "100 MB boş alan" },
            { label: "İnternet", value: "Gerekli" },
            { label: "Steam", value: "Yüklü olmalı" },
          ].map((req, i) => (
            <div key={i} className="flex items-center justify-between p-3 bg-steam-dark rounded-lg">
              <span className="text-sm text-steam-muted">{req.label}</span>
              <span className="text-sm text-white">{req.value}</span>
            </div>
          ))}
        </div>
      </motion.div>

      {/* Instructions */}
      <motion.div
        initial={{ y: 20, opacity: 0 }}
        animate={{ y: 0, opacity: 1 }}
        transition={{ delay: 0.5 }}
        className="p-6 bg-steam-card border border-steam-border rounded-2xl"
      >
        <h3 className="text-lg font-semibold text-white mb-4 flex items-center gap-2">
          <Settings size={20} className="text-steam-blue" />
          Kurulum Adımları
        </h3>
        <div className="space-y-4">
          {[
            "Uygulamayı indirin ve kurun",
            "Uygulamayı yönetici olarak çalıştırın",
            "Tokeninizi alın (uygulama içindeki talimatları izleyin)",
            "Tokeni uygulamaya girin ve bağlanın",
            "Oyunları arayın ve kütüphanenize ekleyin",
            "Steam'i açın ve oyunlarınızı oynayın!",
          ].map((step, i) => (
            <div key={i} className="flex items-start gap-3">
              <div className="w-6 h-6 rounded-full bg-steam-blue/20 flex items-center justify-center flex-shrink-0 mt-0.5">
                <span className="text-xs text-steam-blue font-medium">{i + 1}</span>
              </div>
              <p className="text-sm text-steam-text">{step}</p>
            </div>
          ))}
        </div>
      </motion.div>

      {/* Warning */}
      <motion.div
        initial={{ y: 20, opacity: 0 }}
        animate={{ y: 0, opacity: 1 }}
        transition={{ delay: 0.6 }}
        className="mt-8 p-4 bg-yellow-500/5 border border-yellow-500/20 rounded-xl"
      >
        <div className="flex items-start gap-3">
          <AlertCircle size={18} className="text-yellow-500 flex-shrink-0 mt-0.5" />
          <div>
            <p className="text-sm text-yellow-500 font-medium">Önemli Not</p>
            <p className="text-sm text-steam-muted mt-1">
              Uygulamayı kullanırken Steam hesabınızın açık olması gerekmektedir.
              Lisans hatası alırsanız ayarlardan altyapıyı yeniden kurabilirsiniz.
            </p>
          </div>
        </div>
      </motion.div>
    </motion.div>
  );
}

export default App;
