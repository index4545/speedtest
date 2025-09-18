#!/usr/bin/env python3

import sys
import os
import time
import threading
import concurrent.futures
import requests
import random
import statistics

# Proje dizinini path'e ekle
project_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, project_dir)

class QuickSpeedTest:
    """Hızlı çalışan basit hız testi"""
    
    def __init__(self):
        self.test_servers = [
            "https://speed.cloudflare.com/__down?bytes=10485760",  # 10MB
            "https://bouygues.testdebit.info/10M.iso",
            "https://speedtest.selectel.ru/10MB.bin"
        ]
    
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
    
    def quick_download_test(self, duration=10):
        """Hızlı download testi"""
        total_bytes = 0
        start_time = time.time()
        lock = threading.Lock()
        
        def download_worker(url):
            nonlocal total_bytes
            try:
                response = requests.get(url, stream=True, timeout=10, verify=False)
                for chunk in response.iter_content(chunk_size=8192):
                    if time.time() - start_time >= duration:
                        break
                    if chunk:
                        with lock:
                            total_bytes += len(chunk)
            except:
                pass
        
        # 4 thread ile test
        threads = []
        for url in self.test_servers[:3]:
            thread = threading.Thread(target=download_worker, args=(url,))
            thread.start()
            threads.append(thread)
        
        time.sleep(duration)
        
        for thread in threads:
            if thread.is_alive():
                thread.join(timeout=1)
        
        elapsed = time.time() - start_time
        if elapsed > 0 and total_bytes > 0:
            mbps = (total_bytes * 8) / (elapsed * 1_000_000)
            return round(mbps, 1)
        return 0

    def format_speed(self, mbps):
        """Hızı formatla"""
        if mbps >= 1000:
            return f"{mbps/1000:.1f} Gbps"
        else:
            return f"{mbps:.1f} Mbps"

def main():
    """Ana program"""
    print("\n" + "="*50)
    print("🚀 HIZLI İNTERNET SPEED TEST")
    print("="*50)
    
    tester = QuickSpeedTest()
    
    while True:
        print("\n🎯 MENÜ:")
        print("1. 🔥 Hızlı Test Çalıştır")
        print("2. 🚪 Çıkış")
        
        choice = input("\nSeçiminiz (1-2): ").strip()
        
        if choice == "1":
            print("\n📡 Test başlıyor...")
            
            # Ping
            print("🔍 Ping test ediliyor...", end="", flush=True)
            ping = tester.ping_test()
            print(f" {ping} ms")
            
            # Download
            print("⬇️ İndirme hızı ölçülüyor...", end="", flush=True)
            download_speed = tester.quick_download_test(10)
            print(f" {tester.format_speed(download_speed)}")
            
            # Sonuçlar
            print("\n" + "="*40)
            print("📊 TEST SONUÇLARI")
            print("="*40)
            print(f"🏓 Ping: {ping} ms")
            print(f"⬇️ İndirme: {tester.format_speed(download_speed)}")
            
            # Değerlendirme
            if download_speed >= 500:
                print("🌟 Harika! Çok yüksek hız!")
            elif download_speed >= 100:
                print("👍 İyi hız! 4K video akışı için uygun.")
            elif download_speed >= 25:
                print("📺 Orta hız. HD video için yeterli.")
            else:
                print("🐌 Düşük hız. Bağlantıyı kontrol edin.")
            
            print("="*40)
            
        elif choice == "2":
            print("\n👋 İyi günler!")
            break
        else:
            print("❌ Geçersiz seçim!")

if __name__ == "__main__":
    main()