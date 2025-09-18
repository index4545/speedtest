#!/usr/bin/env python3

import time
import threading
import requests
import urllib3
import socket
import random

# SSL uyarılarını bastır
urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

class FastComStyle:
    """Fast.com tarzı agresif hız testi"""
    
    def __init__(self):
        # En hızlı CDN sunucuları (Fast.com benzeri)
        self.cdn_servers = [
            "https://speed.cloudflare.com/__down?bytes=104857600",
            "https://bouygues.testdebit.info/100M.iso",
            "https://speedtest.selectel.ru/100MB.bin", 
            "https://proof.ovh.net/files/100Mb.dat",
            "https://lg-fra.fdcservers.net/100MBtest.bin",
            "https://speed.hetzner.de/100MB.bin",
            "https://mirror.init7.net/speedtest/data/100mb.bin",
            "http://speedtest.ftp.otenet.gr/files/test100Mb.db",
            "https://lg-ams.fdcservers.net/100MBtest.bin",
            "https://lg-lon.fdcservers.net/100MBtest.bin"
        ]
        self.is_running = False
        self.total_bytes = 0
        self.start_time = 0
        self.lock = threading.Lock()
        self.max_threads = 16  # Agresif thread sayısı
    
    def ping_test(self):
        """Hızlı ping testi"""
        try:
            start_time = time.time()
            sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            sock.settimeout(1)
            result = sock.connect_ex(("1.1.1.1", 80))  # Cloudflare
            sock.close()
            
            if result == 0:
                return round((time.time() - start_time) * 1000, 1)
        except:
            pass
        return 0
    
    def aggressive_worker(self, url, thread_id):
        """Fast.com tarzı agresif worker"""
        try:
            headers = {
                'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
                'Accept': '*/*',
                'Accept-Encoding': 'identity',
                'Connection': 'keep-alive',
                'Cache-Control': 'no-cache',
                'Pragma': 'no-cache'
            }
            
            session = requests.Session()
            session.verify = False
            
            # Sürekli download (Fast.com benzeri)
            while self.is_running:
                try:
                    with session.get(url, stream=True, timeout=10, headers=headers) as response:
                        if response.status_code == 200:
                            for chunk in response.iter_content(chunk_size=65536):  # 64KB
                                if not self.is_running:
                                    break
                                if chunk:
                                    with self.lock:
                                        self.total_bytes += len(chunk)
                        else:
                            time.sleep(0.1)
                except:
                    time.sleep(0.5)
                    continue
                    
        except Exception as e:
            print(f"\n⚠️ T{thread_id}: {str(e)[:20]}")
    
    def fast_com_test(self, duration=25):
        """Fast.com tarzı test"""
        print(f"\n🔥 FAST.COM TARZI AGRESİF TEST")
        print(f"⚡ {duration} saniye, {self.max_threads} thread")
        print("="*50)
        
        # Hızlı ping
        ping = self.ping_test()
        print(f"🏓 Ping: {ping} ms")
        
        # Test başlat
        self.is_running = True
        self.total_bytes = 0
        self.start_time = time.time()
        
        # Maksimum thread ile (Fast.com gibi)
        threads = []
        selected_servers = random.sample(self.cdn_servers, min(8, len(self.cdn_servers)))
        
        # Her server için 2 thread (toplam 16 thread)
        for i, url in enumerate(selected_servers):
            for j in range(2):
                thread = threading.Thread(target=self.aggressive_worker, args=(url, i*2+j+1))
                thread.daemon = True
                thread.start()
                threads.append(thread)
        
        print(f"🚀 {len(threads)} agresif thread başlatıldı!\n")
        
        max_speed = 0
        speeds = []
        
        try:
            # Canlı hız takibi
            for i in range(duration):
                time.sleep(1)
                elapsed = time.time() - self.start_time
                
                if elapsed > 0 and self.total_bytes > 0:
                    current_speed = (self.total_bytes * 8) / (elapsed * 1_000_000)
                    speeds.append(current_speed)
                    max_speed = max(max_speed, current_speed)
                    
                    # Progress
                    progress = (i + 1) / duration
                    bar_length = 20
                    filled = int(bar_length * progress)
                    bar = "█" * filled + "░" * (bar_length - filled)
                    
                    # GB cinsinden
                    gb_downloaded = self.total_bytes / (1024 * 1024 * 1024)
                    
                    print(f"\r🚀 [{bar}] {current_speed:.0f} Mbps | Max: {max_speed:.0f} | {gb_downloaded:.2f} GB", end="", flush=True)
        
        except KeyboardInterrupt:
            print("\n⏹️ Test durduruldu")
        
        finally:
            self.is_running = False
            
            # Final sonuç
            elapsed = time.time() - self.start_time
            if elapsed > 0 and self.total_bytes > 0:
                avg_speed = (self.total_bytes * 8) / (elapsed * 1_000_000)
                
                print(f"\n\n" + "🎯" + "="*55)
                print("📊 FAST.COM TARZI TEST SONUÇLARI")
                print("="*57)
                print(f"🏓 Ping: {ping} ms")
                print(f"⬇️ Ortalama Hız: {avg_speed:.0f} Mbps")
                print(f"🚀 Maksimum Hız: {max_speed:.0f} Mbps")
                print(f"📦 Toplam Veri: {self.total_bytes / (1024*1024*1024):.2f} GB")
                print(f"⏱️ Test Süresi: {elapsed:.1f} saniye")
                print(f"🧵 Thread Sayısı: {len(threads)}")
                
                # Detaylı değerlendirme
                print(f"\n📈 PERFORMANS ANALİZİ:")
                print(f"="*40)
                
                if avg_speed >= 800:
                    print("🌟 MÜKEMMEL! Gigabit'e çok yakın!")
                    print("   Netflix 4K Ultra HD sorunsuz çalışır")
                elif avg_speed >= 500:
                    print("🔥 ÇOK İYİ! Yüksek performans")
                    print("   Tüm streaming servisleri sorunsuz")
                elif avg_speed >= 250:
                    print("👍 İYİ! Orta-yüksek hız")
                    print("   4K video ve oyun için yeterli")
                elif avg_speed >= 100:
                    print("⚡ ORTA! Günlük kullanım için iyi")
                    print("   HD video ve çoklu cihaz kullanımı OK")
                elif avg_speed >= 25:
                    print("📺 DÜŞÜK-ORTA")
                    print("   HD video izleyebilirsiniz")
                else:
                    print("🐌 DÜŞÜK - Sadece temel internet")
                
                # ISP karşılaştırması
                print(f"\n🎯 1000 MBPS ISP PAKETI ANALİZİ:")
                print(f"="*50)
                efficiency = (avg_speed / 1000) * 100
                print(f"📊 Paket Verimliliği: %{efficiency:.1f}")
                
                if efficiency >= 70:
                    print("✅ Mükemmel! ISP'niz vaadini tutuyor")
                elif efficiency >= 50:
                    print("👍 İyi! Kabul edilebilir performans")
                elif efficiency >= 30:
                    print("⚠️ Orta! ISP'nizi kontrol edin")
                elif efficiency >= 10:
                    print("❌ Düşük! ISP'nizle iletişime geçin")
                else:
                    print("🚨 ÇOK DÜŞÜK! Ciddi sorun var!")
                
                # Fast.com karşılaştırması
                print(f"\n🆚 FAST.COM KARŞILAŞTIRMASI:")
                print(f"   Fast.com: 770 Mbps")
                print(f"   Bu test: {avg_speed:.0f} Mbps")
                if avg_speed >= 700:
                    print("   🎯 Fast.com ile yakın sonuç!")
                elif avg_speed >= 400:
                    print("   📈 Fast.com'un yarısına yakın")
                else:
                    print(f"   📉 Fast.com'dan %{((770-avg_speed)/770)*100:.0f} düşük")
                
            else:
                print("\n❌ Test başarısız")

def main():
    """Ana program"""
    print("="*60)
    print("🔥 FAST.COM TARZI MAXIMUM HIZ TESTİ")
    print("="*60)
    print("Netflix Fast.com ile aynı agresif yöntem")
    print("16 thread, sürekli download, CDN optimized")
    print("ISP'nizin 1000 Mbps vaadini doğrulayın!")
    
    tester = FastComStyle()
    tester.fast_com_test(25)
    
    print("\n" + "="*60)
    print("Test tamamlandı! ISP'nizle sonuçları karşılaştırın.")

if __name__ == "__main__":
    main()