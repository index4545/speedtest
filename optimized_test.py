#!/usr/bin/env python3

import time
import threading
import requests
import urllib3
import socket

# SSL uyarılarını bastır
urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

class OptimizedSpeedTest:
    """Optimize edilmiş hız testi"""
    
    def __init__(self):
        # Daha büyük dosyalar ve güvenilir sunucular
        self.test_servers = [
            "https://speed.cloudflare.com/__down?bytes=104857600",  # 100MB
            "https://bouygues.testdebit.info/100M.iso",
            "https://speedtest.selectel.ru/100MB.bin",
            "https://proof.ovh.net/files/100Mb.dat",
            "http://speedtest.ftp.otenet.gr/files/test100Mb.db"
        ]
        self.is_running = False
        self.total_bytes = 0
        self.start_time = 0
        self.lock = threading.Lock()
    
    def ping_test(self):
        """Gelişmiş ping testi"""
        ping_times = []
        for _ in range(3):
            try:
                start_time = time.time()
                sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
                sock.settimeout(2)
                result = sock.connect_ex(("8.8.8.8", 80))
                sock.close()
                
                if result == 0:
                    ping_time = (time.time() - start_time) * 1000
                    ping_times.append(ping_time)
            except:
                continue
        
        return round(sum(ping_times) / len(ping_times), 1) if ping_times else 0
    
    def download_worker(self, url, thread_id):
        """Optimize edilmiş download worker"""
        try:
            headers = {
                'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36',
                'Accept': '*/*',
                'Connection': 'keep-alive'
            }
            
            session = requests.Session()
            session.verify = False
            
            with session.get(url, stream=True, timeout=15, headers=headers) as response:
                if response.status_code == 200:
                    for chunk in response.iter_content(chunk_size=32768):  # 32KB chunks
                        if not self.is_running:
                            break
                        if chunk:
                            with self.lock:
                                self.total_bytes += len(chunk)
        except Exception as e:
            print(f"\n⚠️ Thread {thread_id} hatası: {str(e)[:30]}")
    
    def live_test(self, duration=20):
        """Canlı optimize test"""
        print(f"\n🚀 {duration} saniye optimize edilmiş hız testi...")
        print("CTRL+C ile durdurun\n")
        
        # Ping testi
        print("🔍 Ping test ediliyor...")
        ping = self.ping_test()
        print(f"🏓 Ping: {ping} ms")
        
        # Download testi başlat
        self.is_running = True
        self.total_bytes = 0
        self.start_time = time.time()
        
        # Çoklu thread ile test (6 thread)
        threads = []
        for i, url in enumerate(self.test_servers[:6]):
            thread = threading.Thread(target=self.download_worker, args=(url, i))
            thread.daemon = True
            thread.start()
            threads.append(thread)
        
        print(f"📡 {len(threads)} thread ile test başladı...\n")
        
        try:
            # Canlı güncelleme
            for i in range(duration):
                time.sleep(1)
                elapsed = time.time() - self.start_time
                
                if elapsed > 0 and self.total_bytes > 0:
                    current_speed = (self.total_bytes * 8) / (elapsed * 1_000_000)
                    
                    # Progress bar
                    progress = (i + 1) / duration
                    bar_length = 25
                    filled = int(bar_length * progress)
                    bar = "█" * filled + "░" * (bar_length - filled)
                    
                    # MB cinsinden veri
                    mb_downloaded = self.total_bytes / (1024 * 1024)
                    
                    print(f"\r⬇️ [{bar}] {current_speed:.1f} Mbps | {mb_downloaded:.1f} MB | {i+1}/{duration}s", end="", flush=True)
        
        except KeyboardInterrupt:
            print("\n🛑 Test durduruldu")
        
        finally:
            self.is_running = False
            
            # Son sonuç
            elapsed = time.time() - self.start_time
            if elapsed > 0 and self.total_bytes > 0:
                final_speed = (self.total_bytes * 8) / (elapsed * 1_000_000)
                
                print(f"\n\n" + "="*50)
                print("📊 TEST SONUÇLARI")
                print("="*50)
                print(f"🏓 Ping: {ping} ms")
                print(f"⬇️ Ortalama Hız: {final_speed:.1f} Mbps")
                print(f"📦 İndirilen Veri: {self.total_bytes / (1024*1024):.1f} MB")
                print(f"⏱️ Test Süresi: {elapsed:.1f} saniye")
                
                # Performans değerlendirmesi
                print("\n📈 DEĞERLENDİRME:")
                if final_speed >= 800:
                    print("🌟 Mükemmel! Gigabit'e çok yakın!")
                elif final_speed >= 500:
                    print("🔥 Harika! Çok yüksek hız!")
                elif final_speed >= 250:
                    print("👍 İyi! Yüksek hız aralığı")
                elif final_speed >= 100:
                    print("⚡ Orta-İyi hız. 4K video için yeterli.")
                elif final_speed >= 25:
                    print("📺 Orta hız. HD video akışı için uygun.")
                elif final_speed >= 5:
                    print("🐌 Düşük hız. Temel kullanım için uygun.")
                else:
                    print("❌ Çok düşük hız. Bağlantıyı kontrol edin.")
                
                # ISP karşılaştırması
                print(f"\n🎯 ISP KARŞILAŞTIRMASI:")
                if final_speed < 100:
                    print(f"   • 1000 Mbps paketinizin sadece %{(final_speed/1000)*100:.1f}'ini alıyorsunuz!")
                elif final_speed < 500:
                    print(f"   • 1000 Mbps paketinizin %{(final_speed/1000)*100:.1f}'ini alıyorsunuz")
                else:
                    print(f"   • 1000 Mbps paketinizin %{(final_speed/1000)*100:.1f}'ini alıyorsunuz - Çok iyi!")
                
            else:
                print("\n❌ Test başarısız oldu")

def main():
    """Ana fonksiyon"""
    print("="*60)
    print("🚀 OPTIMIZE EDİLMİŞ CANLI HIZ TESTİ")
    print("="*60)
    print("Netflix Fast.com benzeri çoklu thread test")
    print("1000 Mbps ISP paketinizi doğrulayın!")
    
    tester = OptimizedSpeedTest()
    tester.live_test(20)
    
    print("\n" + "="*60)

if __name__ == "__main__":
    main()