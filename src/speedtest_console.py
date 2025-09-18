#!/usr/bin/env python3
"""
Hızlı İnternet Speed Test - Console Uygulaması
İnternet hızınızı terminal üzerinden test edin
"""

import sys
import os
import json
from datetime import datetime

# Proje dizinini path'e ekle
project_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, project_dir)

from src.speedtest_core import SpeedTest
from src.results_manager import ResultsManager


class ConsoleSpeedTest:
    """Terminal tabanlı hız testi uygulaması"""
    
    def __init__(self):
        self.speedtest = SpeedTest()
        self.results_manager = ResultsManager()
        self.current_test_results = None
        
    def show_banner(self):
        """Başlık banner'ını göster"""
        print("\n" + "="*60)
        print("🚀 HIZLI İNTERNET SPEED TEST")
        print("="*60)
        print("ISP'nizin vadettiği hızları gerçekten alıyor musunuz?")
        print("Bu araçla internet hızınızı doğrulayın!")
        print("="*60)
    
    def show_menu(self):
        """Ana menüyü göster"""
        print("\n🎯 MENÜ SEÇENEKLERİ:")
        print("-" * 40)
        print("1. 🔥 Netflix Tarzı Hızlı Test (Önerilen)")
        print("2. ⚡ Standart Hız Testi")
        print("3. 📊 Test Geçmişini Görüntüle")
        print("4. 💾 Sonuçları Kaydet")
        print("5. 🚪 Çıkış")
        print("-" * 40)
    
    def progress_callback(self, message):
        """Test ilerlemesi için callback"""
        print(f"\r{message}", end="", flush=True)
    
    def run_netflix_test(self):
        """Netflix tarzı hızlı test çalıştır"""
        print("\n🔥 Netflix Tarzı Agresif Test Başlatılıyor...")
        print("Bu test Fast.com benzeri optimizasyonlar kullanır")
        print("-" * 50)
        
        try:
            # Netflix tarzı test
            results = self.speedtest.netflix_style_test(self.progress_callback)
            self.current_test_results = results
            
            # Sonuçları göster
            self.display_results(results, "Netflix Tarzı Test")
            
        except Exception as e:
            print(f"\n❌ Test hatası: {e}")
    
    def run_standard_test(self):
        """Standart hız testi çalıştır"""
        print("\n⚡ Standart Hız Testi Başlatılıyor...")
        print("Detaylı ping, download ve upload testi yapılacak")
        print("-" * 50)
        
        try:
            # Standart test
            results = self.speedtest.run_full_test(self.progress_callback)
            self.current_test_results = results
            
            # Sonuçları göster
            self.display_results(results, "Standart Test")
            
        except Exception as e:
            print(f"\n❌ Test hatası: {e}")
    
    def display_results(self, results, test_type):
        """Test sonuçlarını formatla ve göster"""
        print("\n\n" + "="*60)
        print(f"🎯 {test_type.upper()} SONUÇLARI")
        print("="*60)
        
        # Test bilgileri
        print(f"📅 Test Tarihi: {results.get('timestamp', 'Bilinmiyor')}")
        print(f"🧪 Test Türü: {test_type}")
        
        # Ping sonuçları
        if 'ping' in results and results['ping']:
            ping = results['ping']
            if isinstance(ping, dict) and 'avg' in ping:
                print(f"🏓 Ping: {ping['avg']:.1f} ms (Min: {ping.get('min', 0):.1f}, Max: {ping.get('max', 0):.1f})")
                if ping.get('loss', 0) > 0:
                    print(f"📉 Paket Kaybı: {ping['loss']:.1f}%")
        
        # İndirme hızı
        download_speed = results.get('download_speed', 0)
        download_formatted = self.speedtest.format_speed(download_speed)
        print(f"⬇️  İndirme Hızı: {download_formatted}")
        
        # Yükleme hızı (varsa)
        if 'upload_speed' in results:
            upload_speed = results.get('upload_speed', 0)
            upload_formatted = self.speedtest.format_speed(upload_speed)
            print(f"⬆️  Yükleme Hızı: {upload_formatted}")
        
        # Performans değerlendirmesi
        self.evaluate_performance(download_speed)
        
        print("="*60)
        
        # Otomatik kaydetme önerisi
        print("\n💾 Bu sonuçları kaydetmek ister misiniz? (4 numaralı menü seçeneği)")
    
    def evaluate_performance(self, speed_mbps):
        """Hız performansını değerlendir"""
        print(f"\n📈 PERFORMANS DEĞERLENDİRMESİ:")
        print("-" * 30)
        
        if speed_mbps >= 900:
            print("🌟 Mükemmel! Gigabit hıza çok yakın!")
        elif speed_mbps >= 500:
            print("🔥 Harika! Çok yüksek hız aldığınız.")
        elif speed_mbps >= 250:
            print("👍 İyi! Orta-yüksek hız aralığındasınız.")
        elif speed_mbps >= 100:
            print("⚡ Orta seviye. 4K video için yeterli.")
        elif speed_mbps >= 25:
            print("📺 Temel kullanım için uygun. HD video çalabilir.")
        elif speed_mbps >= 5:
            print("🐌 Düşük hız. Sadece web browsing için uygun.")
        else:
            print("❌ Çok düşük hız. Bağlantıyı kontrol edin.")
    
    def view_history(self):
        """Test geçmişini göster"""
        print("\n📊 TEST GEÇMİŞİ")
        print("-" * 40)
        
        try:
            history = self.results_manager.load_results()
            
            if not history:
                print("Henüz kaydedilmiş test sonucu yok.")
                return
            
            # Son 10 sonucu göster
            recent_results = history[-10:] if len(history) > 10 else history
            recent_results.reverse()  # En yeni önce
            
            for i, result in enumerate(recent_results, 1):
                timestamp = result.get('timestamp', 'Bilinmiyor')
                download = result.get('download_speed', 0)
                upload = result.get('upload_speed', 0)
                ping_avg = 0
                
                if 'ping' in result and isinstance(result['ping'], dict):
                    ping_avg = result['ping'].get('avg', 0)
                
                print(f"{i:2}. {timestamp}")
                print(f"    ⬇️ {self.speedtest.format_speed(download)}")
                if upload > 0:
                    print(f"    ⬆️ {self.speedtest.format_speed(upload)}")
                print(f"    🏓 {ping_avg:.1f} ms")
                print()
                
        except Exception as e:
            print(f"Geçmiş yüklenirken hata: {e}")
    
    def save_results(self):
        """Mevcut test sonuçlarını kaydet"""
        if not self.current_test_results:
            print("❌ Kaydedilecek test sonucu yok. Önce bir test çalıştırın.")
            return
        
        try:
            self.results_manager.save_result(self.current_test_results)
            print("✅ Test sonuçları başarıyla kaydedildi!")
            
            # CSV export önerisi
            response = input("📄 CSV dosyası olarak da dışa aktarmak ister misiniz? (e/h): ").lower().strip()
            if response.startswith('e'):
                csv_file = f"speedtest_results_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv"
                csv_path = os.path.join(self.results_manager.data_dir, csv_file)
                self.results_manager.export_to_csv(csv_path)
                print(f"📊 CSV dosyası oluşturuldu: {csv_path}")
                
        except Exception as e:
            print(f"❌ Kaydetme hatası: {e}")
    
    def run(self):
        """Ana uygulama döngüsü"""
        self.show_banner()
        
        while True:
            self.show_menu()
            
            try:
                choice = input("\n🎯 Seçiminizi yapın (1-5): ").strip()
                
                if choice == "1":
                    self.run_netflix_test()
                elif choice == "2":
                    self.run_standard_test()
                elif choice == "3":
                    self.view_history()
                elif choice == "4":
                    self.save_results()
                elif choice == "5":
                    print("\n👋 İyi günler! Hızlı internetler dileriz!")
                    break
                else:
                    print("❌ Geçersiz seçim. Lütfen 1-5 arası bir sayı girin.")
            
            except KeyboardInterrupt:
                print("\n\n👋 Çıkış yapılıyor...")
                break
            except Exception as e:
                print(f"❌ Beklenmeyen hata: {e}")


if __name__ == "__main__":
    app = ConsoleSpeedTest()
    app.run()