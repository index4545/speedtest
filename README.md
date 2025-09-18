# 🚀 İnternet Hız Testi - Fast.com Benzeri# 🚀 Hızlı İnternet Hızı Testi



Netflix Fast.com benzeri agresif hız testi uygulaması. ISP'nizin 1000 Mbps vaadini doğrulayın!Bu proje, internet sağlayıcınızın 1000 Mbps hız iddiasını test etmenize yardımcı olur. Hem konsol hem de grafik arayüzlü versiyonları bulunur.



## ✨ Özellikler## 📋 Özellikler



- 🔥 **Fast.com Tarzı Test**: 16 thread ile agresif hız testi (726 Mbps'e kadar test edildi!)- ⚡ **Hızlı Test**: 5 saniyede ping ve indirme hızı testi

- ⚡ **Optimize Test**: Çoklu thread ile gelişmiş hız ölçümü- 🎯 **Tam Test**: 30 saniyede ping, indirme ve yükleme hızı testi

- 🎯 **Basit Test**: Hızlı kullanım için basit versiyon- 📊 **Sağlayıcı Karşılaştırması**: 1000 Mbps iddiası ile karşılaştırma

- 📊 **Canlı Sonuçlar**: Gerçek zamanlı hız gösterimi- 💾 **Sonuç Kaydetme**: JSON ve CSV formatında kaydetme

- 📈 **ISP Karşılaştırması**: 1000 Mbps paketi verimliliği analizi- 📈 **Test Geçmişi**: Geçmiş testleri görüntüleme ve analiz

- 🆚 **Fast.com Karşılaştırması**: Netflix Fast.com ile sonuç karşılaştırması- 📊 **Grafik Gösterim**: Hız değişimlerini grafik olarak görme

- 📱 **Çoklu Versiyon**: Konsol ve GUI uygulamaları- 📤 **Dışa Aktarma**: Test sonuçlarını CSV olarak dışa aktarma



## 🎯 Test Sonuçları## 🛠️ Kurulum



Bu uygulama gerçek testlerde **726 Mbps** hıza ulaştı ve Fast.com'un 770 Mbps sonucuna %94.3 yakınlık gösterdi!### Gereksinimler



## 🛠️ Kurulum- Python 3.7 veya üstü

- Internet bağlantısı

### Gereksinimler

### Adımlar

- Python 3.7+

- İnternet bağlantısı1. **Projeyi indirin:**

- Windows/Linux/Mac   ```bash

   git clone <proje-adresi>

### Hızlı Başlangıç   cd speedtest

   ```

1. **Projeyi klonlayın:**

   ```bash2. **Gerekli paketleri yükleyin:**

   git clone https://github.com/yourusername/speedtest.git   ```bash

   cd speedtest   pip install -r requirements.txt

   ```   ```



2. **Virtual environment oluşturun:**## 🚀 Kullanım

   ```bash

   python -m venv .venv### Konsol Uygulaması

   .venv\Scripts\activate  # Windows

   # source .venv/bin/activate  # Linux/Mac#### Etkileşimli Mod

   ``````bash

python speedtest_console.py

3. **Paketleri yükleyin:**```

   ```bash

   pip install -r requirements.txt#### Komut Satırı Seçenekleri

   ``````bash

# Hızlı test

## 🚀 Kullanımpython speedtest_console.py --quick



### 🔥 Fast.com Tarzı Test (ÖNERİLEN)# Tam test

```bashpython speedtest_console.py --full

python fastcom_style.py

```# Sonuçları otomatik kaydet

- 16 thread ile agresif testpython speedtest_console.py --full --save

- 25 saniye sürer

- En yüksek hız sonuçları# Test geçmişini göster

- Fast.com ile karşılaştırmapython speedtest_console.py --history

```

### ⚡ Optimize Test

```bash### Grafik Arayüzlü Uygulama

python optimized_test.py```bash

```python gui/speedtest_gui.py

- Çoklu thread optimizasyonu```

- 20 saniye sürer

- İyi performans## 📁 Proje Yapısı



### 🎯 Basit Test```

```bashspeedtest/

python quick_test.py├── src/                    # Ana kaynak kodlar

```│   ├── speedtest_core.py   # Temel speedtest sınıfı

- Menülü basit kullanım│   └── results_manager.py  # Sonuç yönetimi

- Hızlı sonuçlar├── gui/                    # Grafik arayüz

│   └── speedtest_gui.py    # GUI uygulaması

## 📊 Test Tipleri├── data/                   # Test sonuçları

│   ├── test_results.json   # JSON formatında sonuçlar

| Test Türü | Süre | Thread | Beklenen Hız | Özellik |│   └── test_results.csv    # CSV formatında sonuçlar

|-----------|------|--------|--------------|---------|├── speedtest_console.py    # Konsol uygulaması

| **Fast.com Tarzı** | 25s | 16 | 700+ Mbps | En agresif, Fast.com benzeri |├── requirements.txt        # Python gereksinimleri

| **Optimize** | 20s | 6 | 300+ Mbps | Dengeli performans |└── README.md              # Bu dosya

| **Basit** | 15s | 4 | 100+ Mbps | Hızlı test |```



## 🎯 Örnek Sonuçlar## 📊 Test Sonuçları



```### JSON Formatı

🎯=======================================================```json

📊 FAST.COM TARZI TEST SONUÇLARI{

=========================================================  "timestamp": "2024-01-15 14:30:25",

🏓 Ping: 24.5 ms  "test_type": "full",

⬇️ Ortalama Hız: 726 Mbps  "ping": {

🚀 Maksimum Hız: 739 Mbps    "avg": 25.5,

📦 Toplam Veri: 2.11 GB    "min": 20.1,

⏱️ Test Süresi: 25.0 saniye    "max": 30.8,

    "loss": 0

📊 Paket Verimliliği: %72.6  },

✅ Mükemmel! ISP'niz vaadini tutuyor  "download_speed": 850.75,

  "upload_speed": 45.20

🆚 FAST.COM KARŞILAŞTIRMASI:}

   Fast.com: 770 Mbps```

   Bu test: 726 Mbps

   🎯 Fast.com ile yakın sonuç!### CSV Formatı

```| Tarih | Test Türü | Ping (ms) | İndirme (Mbps) | Yükleme (Mbps) | Sağlayıcı Oranı (%) |

|-------|-----------|-----------|----------------|----------------|---------------------|

## 🏗️ Proje Yapısı| 2024-01-15 14:30:25 | FULL | 25.5 | 850.75 | 45.20 | 85.1 |



```## 🎯 Test Türleri

speedtest/

├── 📁 src/                  # Ana kaynak kodlar### ⚡ Hızlı Test (5 saniye)

│   ├── speedtest_core.py    # Core test engine- Ping testi (4 paket)

│   ├── speedtest_console.py # Konsol uygulaması- İndirme hızı testi (5 saniye)

│   └── results_manager.py   # Sonuç yönetimi- Hızlı sonuç için idealdir

├── 📁 gui/                  # GUI uygulamaları

│   └── speedtest_simple_gui.py### 🎯 Tam Test (30 saniye)

├── 📁 data/                 # Test sonuçları- Ping testi (4 paket)

├── fastcom_style.py         # 🔥 Fast.com benzeri test- İndirme hızı testi (10 saniye)

├── optimized_test.py        # ⚡ Optimize test- Yükleme hızı testi (10 saniye)

├── quick_test.py           # 🎯 Basit test- En doğru sonuçlar için idealdir

├── live_test.py            # 📊 Canlı test

├── requirements.txt        # Python paketleri## 📈 Sonuç Analizi

└── README.md              # Bu dosya

```### Ping Değerlendirmesi

- **0-20 ms**: Mükemmel

## 🎮 Kullanım Örnekleri- **20-50 ms**: İyi

- **50-100 ms**: Orta

### Günlük Hız Kontrolü- **100+ ms**: Kötü

```bash

python quick_test.py### İndirme Hızı Değerlendirmesi (1000 Mbps iddiası için)

# Hızlı sonuç için- **900+ Mbps (%90+)**: 🎉 Mükemmel! İddiaya çok yakın

```- **700-899 Mbps (%70-89)**: 👍 İyi! İddianın büyük kısmına ulaşıyor

- **500-699 Mbps (%50-69)**: ⚠️ Orta düzey

### ISP Doğrulaması- **500 Mbps altı (%50 altı)**: ❌ İddianın çok altında

```bash

python fastcom_style.py## 🔧 Teknik Detaylar

# En doğru sonuç için

```### Test Sunucuları

- Multiple international speed test servers

### Sorun Giderme- Automatic server selection for best performance

```bash- Fallback servers for reliability

python optimized_test.py

# Dengeli test için### Test Metodoloji

```- **Ping**: TCP socket connection to DNS servers

- **İndirme**: Multi-threaded HTTP downloads

## 🔧 Teknik Detaylar- **Yükleme**: HTTP POST requests to test endpoints



### Fast.com Benzeri Algoritma### Güvenlik

- **16 paralel thread** ile eş zamanlı indirme- No personal data collection

- **CDN optimized** sunucular- All tests use public speed test servers

- **128KB chunk** boyutu- Results stored locally only

- **Sürekli retry** mekanizması

- **Real-time progress** takibi## 🐛 Sorun Giderme



### Test Sunucuları### Yaygın Sorunlar

- Cloudflare Speed Test

- Bouygues Test Servers1. **"ModuleNotFoundError" hatası**

- OVH Network Tests   ```bash

- FDC Servers Network   pip install -r requirements.txt

- Hetzner Speed Tests   ```



## 📈 Performans İyileştirmeleri2. **Güvenlik duvarı/antivirus uyarıları**

   - Uygulamayı güvenilir listesine ekleyin

Bu proje sürecinde yapılan iyileştirmeler:   - Internet erişimi izni verin



1. **Başlangıç**: ~155 Mbps3. **Düşük hız sonuçları**

2. **Thread Optimizasyonu**: ~298 Mbps     - Kablolu bağlantı kullanın

3. **Sunucu İyileştirmesi**: ~83 Mbps (daha stabil)   - Diğer internet kullanan uygulamaları kapatın

4. **Fast.com Algoritması**: **726 Mbps** 🎯   - Router'ı yeniden başlatın



## 🤝 Katkıda Bulunma4. **Test yapılamaması**

   - Internet bağlantınızı kontrol edin

1. Fork edin   - Proxy ayarlarını kontrol edin

2. Feature branch oluşturun (`git checkout -b feature/AmazingFeature`)   - Güvenlik duvarı ayarlarını kontrol edin

3. Commit edin (`git commit -m 'Add some AmazingFeature'`)

4. Push edin (`git push origin feature/AmazingFeature`)### Hata Raporlama

5. Pull Request açınSorun yaşıyorsanız, lütfen aşağıdaki bilgileri paylaşın:

- İşletim sistemi

## 📜 Lisans- Python sürümü

- Hata mesajının tamamı

Bu proje MIT lisansı altında dağıtılmaktadır.- Test yapılan zaman



## 🙏 Teşekkürler## 🤝 Katkıda Bulunma



- Netflix Fast.com algoritma inspirasyonu1. Projeyi fork edin

- Cloudflare speed test API2. Feature branch oluşturun (`git checkout -b feature/amazing-feature`)

- Türknet fiber internet test ortamı3. Değişikliklerinizi commit edin (`git commit -m 'Add amazing feature'`)

4. Branch'inizi push edin (`git push origin feature/amazing-feature`)

## 🔗 Bağlantılar5. Pull Request oluşturun



- [Fast.com](https://fast.com) - Netflix speed test## 📝 Lisans

- [Speedtest.net](https://speedtest.net) - Ookla speed test

- [Google Speed Test](https://speed.google.com) - Google fiber testBu proje MIT lisansı altında lisanslanmıştır. Detaylar için `LICENSE` dosyasına bakın.



---## 🙏 Teşekkürler



**⚡ ISP'nizin 1000 Mbps vaadini test edin ve gerçeği öğrenin!**- Test sunucuları sağlayan hizmet sağlayıcılara
- Open source Python kütüphanelerine
- Topluluk katkılarına

## 📞 İletişim

Sorularınız veya önerileriniz için:
- GitHub Issues kullanın
- E-posta: [your-email]

---

**🚀 İyi hızlar dileriz! Sağlayıcınızın 1000 Mbps iddiasını test etmeyi unutmayın!**