#!/usr/bin/env python3

import time
import threading
import requests
import urllib3

# SSL uyarılarını bastır
urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

class LiveSpeedTest:
    """Canlı hız testi"""
    
    def __init__(self):
        self.test_servers = [
            "https://speed.cloudflare.com/__down?bytes=10485760",  # 10MB
            "https://bouygues.testdebit.info/10M.iso",
            "https://speedtest.selectel.ru/10MB.bin"
        ]
        self.is_running = False
        self.total_bytes = 0
        self.start_time = 0
    
    def ping_test(self):
        """Basit ping testi"""
        import socket
        try:
            start_time = time.time()
            sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            sock.settimeout(3)
            result = sock.connect_ex(("8.8.8.8", 80))
            sock.close()
            
            if result == 0:
                ping_time = (time.time() - start_time) * 1000
                return round(ping_time, 1)
        except:
            pass
        return 0
    
    def download_worker(self, url):
        """Download worker thread"""
        try:
            response = requests.get(url, stream=True, timeout=10, verify=False)
            for chunk in response.iter_content(chunk_size=8192):
                if not self.is_running:
                    break
                if chunk:
                    self.total_bytes += len(chunk)
        except:
            pass
    
    def live_test(self, duration=15):
        """Canlı test"""
        print(f"\n🚀 {duration} saniye canlı hız testi başlıyor...")
        print("CTRL+C ile durdurun\n")
        
        # Ping testi
        ping = self.ping_test()
        print(f"🏓 Ping: {ping} ms")
        
        # Download testi başlat
        self.is_running = True
        self.total_bytes = 0
        self.start_time = time.time()
        
        # Threadleri başlat
        threads = []
        for url in self.test_servers:
            thread = threading.Thread(target=self.download_worker, args=(url,))
            thread.daemon = True
            thread.start()
            threads.append(thread)
        
        try:
            # Canlı güncelleme
            for i in range(duration):
                time.sleep(1)
                elapsed = time.time() - self.start_time
                
                if elapsed > 0 and self.total_bytes > 0:
                    current_speed = (self.total_bytes * 8) / (elapsed * 1_000_000)
                    
                    # Progress bar
                    progress = (i + 1) / duration
                    bar_length = 30
                    filled = int(bar_length * progress)
                    bar = "█" * filled + "░" * (bar_length - filled)
                    
                    print(f"\r⬇️ [{bar}] {current_speed:.1f} Mbps ({i+1}/{duration}s)", end="", flush=True)
        
        except KeyboardInterrupt:
            print("\n🛑 Test durduruldu")
        
        finally:
            self.is_running = False
            
            # Son sonuç
            elapsed = time.time() - self.start_time
            if elapsed > 0 and self.total_bytes > 0:
                final_speed = (self.total_bytes * 8) / (elapsed * 1_000_000)
                
                print(f"\n\n📊 SONUÇ:")
                print(f"🏓 Ping: {ping} ms")
                print(f"⬇️ Ortalama Hız: {final_speed:.1f} Mbps")
                print(f"📦 İndirilen Veri: {self.total_bytes / (1024*1024):.1f} MB")
                
                if final_speed >= 500:
                    print("🌟 Mükemmel hız!")
                elif final_speed >= 100:
                    print("👍 İyi hız!")
                elif final_speed >= 25:
                    print("📺 Orta hız")
                else:
                    print("🐌 Düşük hız")
            else:
                print("\n❌ Test başarısız")

def main():
    """Ana fonksiyon"""
    print("="*50)
    print("🚀 CANLI İNTERNET HIZ TESTİ")
    print("="*50)
    print("Bu test canlı olarak hızınızı gösterir")
    print("CTRL+C ile istediğiniz zaman durdurun")
    
    tester = LiveSpeedTest()
    tester.live_test(15)
    
    print("\n" + "="*50)

if __name__ == "__main__":
    main()