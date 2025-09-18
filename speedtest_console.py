#!/usr/bin/env python3
"""
Konsol tabanlı İnternet Hız Testi Uygulaması
Kullanım: python speedtest_console.py
"""

import sys
import os
import argparse
import json
from datetime import datetime

# Ana modülü import et
sys.path.append(os.path.join(os.path.dirname(__file__), 'src'))
from speedtest_core import SpeedTest


class ConsoleSpeedTest:
    """Konsol tabanlı speedtest uygulaması"""
    
    def __init__(self):
        self.speedtest = SpeedTest()
        self.results_file = os.path.join(os.path.dirname(__file__), '..', 'data', 'test_results.json')
        
    def print_banner(self):
        """Uygulama başlığını yazdır"""
        print("\n" + "="*60)
        print("          🚀 HIZLI İNTERNET HIZI TESTİ 🚀")
        print("="*60)
        print("1000 Mbps sağlayıcı iddiasını test edelim!")
        print("="*60 + "\n")
    
    def print_progress(self, message: str):
        """İlerleme mesajını yazdır"""
        print(f"⏳ {message}")
    
    def run_quick_test(self):
        """Hızlı test modu"""
        print("🔥 HIZLI TEST MODU 🔥\n")
        
        # Sadece ping ve indirme testi
        results = {}
        
        print("📡 Ping testi yapılıyor...")
        ping_result = self.speedtest.ping_test()
        results['ping'] = ping_result
        print(f"   ✅ Ping: {ping_result['avg']:.1f} ms\n")
        
        print("⬇️  İndirme hızı test ediliyor (5 saniye)...")
        download_speed = self.speedtest.download_test(test_duration=5)
        results['download_speed'] = download_speed
        print(f"   ✅ İndirme: {self.speedtest.format_speed(download_speed)}\n")
        
        results['timestamp'] = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        results['test_type'] = 'quick'
        
        return results
    
    def run_full_test(self):
        """Tam test modu"""
        print("🎯 TAM TEST MODU 🎯\n")
        print("Bu test yaklaşık 30 saniye sürecek...\n")
        
        results = self.speedtest.run_full_test(self.print_progress)
        results['test_type'] = 'full'
        
        return results
    
    def save_results(self, results):
        """Test sonuçlarını dosyaya kaydet"""
        try:
            # Dizini oluştur
            os.makedirs(os.path.dirname(self.results_file), exist_ok=True)
            
            # Mevcut sonuçları oku
            if os.path.exists(self.results_file):
                with open(self.results_file, 'r', encoding='utf-8') as f:
                    all_results = json.load(f)
            else:
                all_results = []
            
            # Yeni sonucu ekle
            all_results.append(results)
            
            # Dosyaya kaydet
            with open(self.results_file, 'w', encoding='utf-8') as f:
                json.dump(all_results, f, indent=2, ensure_ascii=False)
                
            print(f"📁 Sonuçlar kaydedildi: {self.results_file}")
            
        except Exception as e:
            print(f"❌ Kaydetme hatası: {e}")
    
    def show_history(self):
        """Geçmiş test sonuçlarını göster"""
        try:
            if not os.path.exists(self.results_file):
                print("📋 Henüz test geçmişi bulunmuyor.")
                return
            
            with open(self.results_file, 'r', encoding='utf-8') as f:
                all_results = json.load(f)
            
            if not all_results:
                print("📋 Test geçmişi boş.")
                return
            
            print("\n" + "="*60)
            print("📈 TEST GEÇMİŞİ")
            print("="*60)
            
            for i, result in enumerate(all_results[-10:], 1):  # Son 10 test
                test_type = result.get('test_type', 'unknown')
                ping = result.get('ping', {}).get('avg', 0)
                download = result.get('download_speed', 0)
                upload = result.get('upload_speed', 0)
                timestamp = result.get('timestamp', 'Bilinmiyor')
                
                print(f"\n{i}. {timestamp} ({test_type.upper()})")
                print(f"   Ping: {ping:.1f} ms")
                print(f"   ⬇️  İndirme: {self.speedtest.format_speed(download)}")
                if upload > 0:
                    print(f"   ⬆️  Yükleme: {self.speedtest.format_speed(upload)}")
            
            print("="*60)
            
        except Exception as e:
            print(f"❌ Geçmiş okuma hatası: {e}")
    
    def display_results(self, results):
        """Test sonuçlarını güzel formatta göster"""
        print("\n" + "="*60)
        print("🎉 TEST SONUÇLARI 🎉")
        print("="*60)
        
        # Zaman damgası
        print(f"🕐 Test Zamanı: {results['timestamp']}")
        print(f"🔧 Test Türü: {results.get('test_type', 'unknown').upper()}")
        
        # Ping sonuçları
        ping = results.get('ping', {})
        if ping:
            print(f"\n📡 PING TESTİ:")
            print(f"   • Ortalama: {ping.get('avg', 0):.1f} ms")
            print(f"   • En düşük: {ping.get('min', 0):.1f} ms")
            print(f"   • En yüksek: {ping.get('max', 0):.1f} ms")
            print(f"   • Paket kaybı: {ping.get('loss', 0):.1f}%")
        
        # İndirme hızı
        download = results.get('download_speed', 0)
        print(f"\n⬇️  İNDİRME HIZI: {self.speedtest.format_speed(download)}")
        
        # 1000 Mbps ile karşılaştırma
        if download > 0:
            percentage = (download / 1000) * 100
            print(f"   📊 Sağlayıcı iddiasının %{percentage:.1f}'i")
            
            if percentage >= 90:
                print("   🎉 Mükemmel! İddiaya çok yakın!")
            elif percentage >= 70:
                print("   👍 İyi! İddianın büyük bir kısmına ulaşıyor")
            elif percentage >= 50:
                print("   ⚠️  Orta düzey. İddianın yarısına yakın")
            else:
                print("   ❌ İddianın çok altında kalmış")
        
        # Yükleme hızı (varsa)
        upload = results.get('upload_speed', 0)
        if upload > 0:
            print(f"\n⬆️  YÜKLEME HIZI: {self.speedtest.format_speed(upload)}")
        
        # Tavsiyeler
        print(f"\n💡 TAVSİYELER:")
        if download < 100:
            print("   • Kablosuz bağlantı yerine kablo kullanmayı deneyin")
            print("   • Router'ınızı yeniden başlatın")
            print("   • İnternet sağlayıcınızla iletişime geçin")
        elif download < 500:
            print("   • Sonuçlar makul görünüyor")
            print("   • Daha iyi sonuçlar için kablolu bağlantı kullanın")
        else:
            print("   • Harika hızlar! İnternet bağlantınız çok iyi!")
        
        print("="*60)
    
    def interactive_menu(self):
        """Etkileşimli menü"""
        while True:
            print("\n" + "="*40)
            print("🚀 İNTERNET HIZ TESTİ MENÜSÜ")
            print("="*40)
            print("1. ⚡ Hızlı Test (8 saniye)")
            print("2. 🎯 Tam Test (45 saniye)")
            print("3. 🔥 Netflix-Style Test (15 saniye)")
            print("4. 📈 Test Geçmişi")
            print("5. ❌ Çıkış")
            print("="*40)
            
            choice = input("Seçiminiz (1-5): ").strip()
            
            if choice == '1':
                self.print_banner()
                results = self.run_quick_test()
                self.display_results(results)
                
                save = input("\n💾 Sonuçları kaydetmek istiyor musunuz? (e/h): ").strip().lower()
                if save in ['e', 'evet', 'y', 'yes']:
                    self.save_results(results)
                    
            elif choice == '2':
                self.print_banner()
                results = self.run_full_test()
                self.display_results(results)
                
                save = input("\n💾 Sonuçları kaydetmek istiyor musunuz? (e/h): ").strip().lower()
                if save in ['e', 'evet', 'y', 'yes']:
                    self.save_results(results)
                    
            elif choice == '3':
                self.print_banner()
                print("🔥 NETFLIX-STYLE TEST MODU 🔥\n")
                print("Fast.com benzeri agresif test başlıyor...\n")
                
                # Ping testi
                print("📡 Ping testi yapılıyor...")
                ping_result = self.speedtest.ping_test()
                print(f"   ✅ Ping: {ping_result['avg']:.1f} ms\n")
                
                # Netflix-style test
                print("🚀 Netflix-style hız testi yapılıyor (15 saniye)...")
                netflix_speed = self.speedtest.netflix_style_test(test_duration=15)
                print(f"   ✅ Netflix-Style Hız: {self.speedtest.format_speed(netflix_speed)}\n")
                
                # Normal test ile karşılaştırma
                print("📊 Normal test ile karşılaştırma yapılıyor...")
                normal_speed = self.speedtest.download_test(test_duration=8)
                print(f"   ✅ Normal Test Hızı: {self.speedtest.format_speed(normal_speed)}\n")
                
                # Sonuçları hazırla
                results = {
                    'timestamp': datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                    'test_type': 'netflix_style',
                    'ping': ping_result,
                    'download_speed': netflix_speed,
                    'normal_speed': normal_speed,
                    'upload_speed': 0
                }
                
                # Karşılaştırmalı sonuçları göster
                print("\n" + "="*60)
                print("🔥 NETFLIX-STYLE TEST SONUÇLARI 🔥")
                print("="*60)
                print(f"🕐 Test Zamanı: {results['timestamp']}")
                print(f"📡 Ping: {ping_result['avg']:.1f} ms")
                print(f"🚀 Netflix-Style Hız: {self.speedtest.format_speed(netflix_speed)}")
                print(f"📊 Normal Test Hızı: {self.speedtest.format_speed(normal_speed)}")
                
                if netflix_speed > normal_speed:
                    boost = ((netflix_speed - normal_speed) / normal_speed) * 100
                    print(f"⚡ Netflix-style boost: +{boost:.1f}%")
                
                netflix_percentage = (netflix_speed / 1000) * 100 if netflix_speed > 0 else 0
                print(f"📈 Sağlayıcı İddiası: %{netflix_percentage:.1f}")
                print("="*60)
                
                save = input("\n💾 Sonuçları kaydetmek istiyor musunuz? (e/h): ").strip().lower()
                if save in ['e', 'evet', 'y', 'yes']:
                    self.save_results(results)
                    
            elif choice == '4':
                self.show_history()
                
            elif choice == '5':
                print("\n👋 Güle güle! İyi hızlar dileriz!")
                break
                
            else:
                print("❌ Geçersiz seçim! Lütfen 1-5 arası bir sayı girin.")


def main():
    """Ana fonksiyon"""
    parser = argparse.ArgumentParser(description='İnternet Hızı Testi Uygulaması')
    parser.add_argument('--quick', '-q', action='store_true', help='Hızlı test yap')
    parser.add_argument('--full', '-f', action='store_true', help='Tam test yap')
    parser.add_argument('--history', '--hist', action='store_true', help='Test geçmişini göster')
    parser.add_argument('--save', '-s', action='store_true', help='Sonuçları otomatik kaydet')
    
    args = parser.parse_args()
    
    app = ConsoleSpeedTest()
    
    if args.history:
        app.show_history()
        return
    
    if args.quick:
        app.print_banner()
        results = app.run_quick_test()
        app.display_results(results)
        if args.save:
            app.save_results(results)
            
    elif args.full:
        app.print_banner()
        results = app.run_full_test()
        app.display_results(results)
        if args.save:
            app.save_results(results)
            
    else:
        # Etkileşimli mod
        app.print_banner()
        app.interactive_menu()


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n👋 Test iptal edildi. İyi günler!")
    except Exception as e:
        print(f"\n❌ Beklenmeyen hata: {e}")
        print("Lütfen internet bağlantınızı kontrol edin ve tekrar deneyin.")