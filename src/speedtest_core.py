#!/usr/bin/env python3"""

"""Internet Hız Testi Modülü - Geliştirilmiş Versiyon

Hızlı İnternet Speed Test Core ModuleBu modül internet indirme, yükleme ve ping hızlarını daha doğru ölçer.

Netflix Fast.com benzeri optimizasyonlar içerir"""

"""

import time

import timeimport requests

import socketimport threading

import requestsimport statistics

import randomfrom typing import Dict, List, Tuple, Optional

import statisticsfrom urllib.parse import urlparse

import threadingimport socket

import concurrent.futuresimport os

import osimport random

from typing import Dict, List, anyimport concurrent.futures

import urllib3



# SSL uyarılarını bastırclass SpeedTest:

urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)    """Geliştirilmiş İnternet hızı test sınıfı"""

    

    def __init__(self):

class SpeedTest:        # Netflix Fast.com benzeri optimize edilmiş sunucular + mevcut sunucular

    """Gelişmiş internet hız testi sınıfı"""        self.test_servers = [

                # Netflix benzeri büyük CDN sunucuları

    def __init__(self):            "https://cachefly.cachefly.net/100mb.test",

        """Hız testi sınıfını başlat"""            "https://cachefly.cachefly.net/50mb.test",

        self.ping_servers = [            "https://cachefly.cachefly.net/10mb.test",

            "8.8.8.8",  # Google DNS            # Türkiye'ye yakın sunucular

            "1.1.1.1",  # Cloudflare DNS            "https://fra-de-ping.vultr.com/vultr.com.100MB.bin",

            "208.67.222.222",  # OpenDNS            "https://ams-nl-ping.vultr.com/vultr.com.100MB.bin",

            "4.2.2.2",  # Level3 DNS            # Genel amaçlı hızlı sunucular

        ]            "https://proof.ovh.net/files/100Mb.dat",

                    "https://proof.ovh.net/files/10Mb.dat", 

        # Güvenilir ve hızlı test sunucuları            "http://ipv4.download.thinkbroadband.com/100MB.zip",

        self.test_servers = [            "http://ipv4.download.thinkbroadband.com/50MB.zip",

            "https://speed.cloudflare.com/__down?bytes=104857600",  # 100MB            "http://ipv4.download.thinkbroadband.com/20MB.zip",

            "https://bouygues.testdebit.info/100M.iso",            # Yedek sunucular

            "https://speedtest.selectel.ru/100MB.bin",            "https://speedtest.selectel.ru/100MB",

            "https://proof.ovh.net/files/100Mb.dat",            "https://speedtest.selectel.ru/50MB"

            "https://lg-fra.fdcservers.net/100MBtest.bin",        ]

            "https://speed.hetzner.de/100MB.bin",        

            "https://mirror.init7.net/speedtest/data/100mb.bin",        # Test için kullanılacak sunucular (ping testi için)

            "http://speedtest.ftp.otenet.gr/files/test100Mb.db",        self.ping_servers = [

            "https://lg-ams.fdcservers.net/100MBtest.bin",            "8.8.8.8",  # Google DNS

            "https://lg-lon.fdcservers.net/100MBtest.bin"            "1.1.1.1",  # Cloudflare DNS  

        ]            "208.67.222.222",  # OpenDNS

                    "9.9.9.9",   # Quad9 DNS

        # Gelişmiş ayarlar            "77.88.8.8"  # Yandex DNS

        self.max_threads = 8        ]

        self.chunk_size = 64 * 1024  # 64KB chunks        

        self.timeout = 15        # Netflix Fast.com benzeri agresif ayarlar

            self.chunk_size = 131072  # 128KB chunk boyutu (daha büyük)

    def ping_test(self, host: str, port: int = 80, count: int = 4) -> Dict[str, float]:        self.max_threads = 16  # Daha fazla thread (Fast.com benzeri)

        """        

        TCP socket ping testi    def ping_test(self, host: str = "8.8.8.8", count: int = 4) -> Dict[str, float]:

                """

        Args:        Geliştirilmiş ping testi - daha gerçekçi sonuçlar

            host: Test edilecek host        

            port: Port numarası        Args:

            count: Ping sayısı            host: Test edilecek sunucu

                        count: Ping sayısı

        Returns:            

            Dict: Ping istatistikleri        Returns:

        """            Dict: min, max, avg ping değerleri (ms cinsinden)

        ping_times = []        """

        successful_pings = 0        ping_times = []

                

        for i in range(count):        # Sadece Google DNS kullan - daha stabil

            try:        test_hosts = ["8.8.8.8"] if host == "8.8.8.8" else [host]

                start_time = time.time()        

                sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)        for test_host in test_hosts:

                sock.settimeout(5)            host_pings = []

                result = sock.connect_ex((host, port))            for _ in range(count):

                sock.close()                try:

                                    start_time = time.time()

                if result == 0:                    

                    ping_time = (time.time() - start_time) * 1000                    # Basit TCP ping - daha güvenilir

                    ping_times.append(ping_time)                    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

                    successful_pings += 1                    sock.settimeout(2)

                                        result = sock.connect_ex((test_host, 53))

            except Exception:                    end_time = time.time()

                continue                    sock.close()

                            

        if ping_times:                    if result == 0:

            return {                        ping_time = (end_time - start_time) * 1000

                "min": round(min(ping_times), 2),                        # Mantıklı ping aralığında tut (5-500ms)

                "max": round(max(ping_times), 2),                        if 5 <= ping_time <= 500:

                "avg": round(statistics.mean(ping_times), 2),                            host_pings.append(ping_time)

                "loss": round((count - successful_pings) / count * 100, 1)                        

            }                except Exception:

        else:                    continue

            return {"min": 0, "max": 0, "avg": 0, "loss": 100}                    

                    time.sleep(0.2)  # Pingler arası kısa bekleme

    def download_test(self, test_duration: int = 10) -> float:            

        """            # Bu host için sonuçları al

        Geliştirilmiş indirme hızı testi            if host_pings:

                        ping_times.extend(host_pings)

        Args:        

            test_duration: Test süresi (saniye)        if not ping_times:

                        return {"min": 0, "max": 0, "avg": 0, "loss": 100}

        Returns:            

            float: İndirme hızı (Mbps)        return {

        """            "min": min(ping_times),

        total_bytes = 0            "max": max(ping_times),

        start_time = time.time()            "avg": statistics.mean(ping_times),

        lock = threading.Lock()            "loss": max(0, ((count * len(test_hosts) - len(ping_times)) / (count * len(test_hosts))) * 100)

                }

        def download_worker(url: str, thread_id: int):    

            nonlocal total_bytes    def netflix_style_test(self, test_duration: int = 15) -> float:

            try:        """

                headers = {        Netflix Fast.com benzeri agresif hız testi

                    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36',        

                    'Accept': '*/*',        Args:

                    'Accept-Encoding': 'identity',            test_duration: Test süresi (saniye)

                    'Connection': 'keep-alive'            

                }        Returns:

                            float: İndirme hızı (Mbps)

                session = requests.Session()        """

                session.verify = False        total_bytes = 0

                        start_time = time.time()

                with session.get(url, stream=True, timeout=15, headers=headers) as response:        lock = threading.Lock()

                    response.raise_for_status()        

                    thread_bytes = 0        # Fast.com benzeri en iyi sunucuları seç

                            priority_servers = [

                    for chunk in response.iter_content(chunk_size=self.chunk_size):            "https://cachefly.cachefly.net/100mb.test",

                        current_time = time.time()            "https://fra-de-ping.vultr.com/vultr.com.100MB.bin",

                        if current_time - start_time >= test_duration:            "https://ams-nl-ping.vultr.com/vultr.com.100MB.bin",

                            break            "https://proof.ovh.net/files/100Mb.dat"

                                    ]

                        if chunk:        

                            thread_bytes += len(chunk)        def aggressive_download_worker(url: str, thread_id: int):

                                        nonlocal total_bytes

                            if thread_bytes % (1024 * 1024) == 0:            try:

                                with lock:                # Fast.com benzeri agresif başlıklar

                                    total_bytes += thread_bytes                headers = {

                                    thread_bytes = 0                    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36',

                                        'Accept': '*/*',

                    if thread_bytes > 0:                    'Accept-Encoding': 'identity',

                        with lock:                    'Connection': 'keep-alive',

                            total_bytes += thread_bytes                    'Cache-Control': 'no-cache',

                                                'Pragma': 'no-cache'

            except Exception as e:                }

                if "403" not in str(e) and "404" not in str(e):                

                    print(f"Thread {thread_id} hatası: {e}")                session = requests.Session()

                        session.verify = False

        selected_urls = random.sample(self.test_servers, min(8, len(self.test_servers)))                import urllib3

                        urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

        with concurrent.futures.ThreadPoolExecutor(max_workers=8) as executor:                

            futures = []                # Sürekli indirme (Fast.com benzeri)

            for i, url in enumerate(selected_urls):                attempt = 0

                future = executor.submit(download_worker, url, i)                while time.time() - start_time < test_duration and attempt < 5:

                futures.append(future)                    try:

                                    with session.get(url, stream=True, timeout=10, headers=headers) as response:

            time.sleep(test_duration)                            if response.status_code == 200:

                                            thread_bytes = 0

            for future in futures:                                

                future.cancel()                                for chunk in response.iter_content(chunk_size=self.chunk_size):

                                            current_time = time.time()

        elapsed_time = time.time() - start_time                                    if current_time - start_time >= test_duration:

                                                break

        if elapsed_time > 0 and total_bytes > 0:                                        

            mbps = (total_bytes * 8) / (elapsed_time * 1_000_000)                                    if chunk:

            return round(mbps, 2)                                        thread_bytes += len(chunk)

                                                

        return 0.0                                        # Daha sık güncelleme (her 512KB)

                                            if thread_bytes % (512 * 1024) == 0:

    def upload_test(self, test_duration: int = 10) -> float:                                            with lock:

        """                                                total_bytes += thread_bytes

        Geliştirilmiş yükleme hızı testi                                                thread_bytes = 0

                                        

        Args:                                # Kalan verileri ekle

            test_duration: Test süresi (saniye)                                if thread_bytes > 0:

                                                with lock:

        Returns:                                        total_bytes += thread_bytes

            float: Yükleme hızı (Mbps)                                        

        """                                attempt += 1

        # Daha büyük test verisi (5MB)                            else:

        test_data = os.urandom(5 * 1024 * 1024)  # Random veri, sıkıştırma dirençli                                break

                                        

        # Daha güvenilir upload sunucuları                    except Exception:

        upload_servers = [                        attempt += 1

            "https://httpbin.org/post",                        time.sleep(0.1)

            "https://postman-echo.com/post",                        

            "https://eu.httpbin.org/post"            except Exception as e:

        ]                if "404" not in str(e) and "403" not in str(e):

                            print(f"Netflix-style thread {thread_id} hatası: {e}")

        total_bytes = 0        

        start_time = time.time()        # Fast.com benzeri yüksek paralellik

        lock = threading.Lock()        with concurrent.futures.ThreadPoolExecutor(max_workers=self.max_threads) as executor:

                    futures = []

        def upload_worker(url: str, thread_id: int):            

            nonlocal total_bytes            # Her sunucu için birden fazla thread

            try:            for i, url in enumerate(priority_servers[:4]):

                headers = {                for thread_num in range(4):  # Her sunucu için 4 thread

                    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36',                    future = executor.submit(aggressive_download_worker, url, i*4 + thread_num)

                    'Content-Type': 'application/octet-stream'                    futures.append(future)

                }            

                            # Test süresince bekle

                upload_count = 0            time.sleep(test_duration)

                while time.time() - start_time < test_duration and upload_count < 10:            

                    try:            # Threadleri zorla bitir

                        response = requests.post(url, data=test_data, timeout=8, headers=headers)            for future in futures:

                        if response.status_code == 200:                future.cancel()

                            with lock:        

                                total_bytes += len(test_data)        elapsed_time = time.time() - start_time

                            upload_count += 1        

                        else:        if elapsed_time > 0 and total_bytes > 0:

                            break  # Sunucu sorunu varsa thread'i durdur            # Mbps hesapla

                    except requests.exceptions.Timeout:            mbps = (total_bytes * 8) / (elapsed_time * 1_000_000)

                        break  # Timeout olursa thread'i durdur            return round(mbps, 2)

                    except Exception:        

                        break        return 0.0

                            

            except Exception as e:    def download_test(self, test_duration: int = 10) -> float:

                print(f"Thread {thread_id} yükleme hatası: {e}")        """

                Geliştirilmiş indirme hızı testi

        # Paralel upload threadleri başlat        

        with concurrent.futures.ThreadPoolExecutor(max_workers=min(4, len(upload_servers))) as executor:        Args:

            futures = []            test_duration: Test süresi (saniye)

            for i, url in enumerate(upload_servers[:4]):  # En fazla 4 thread            

                future = executor.submit(upload_worker, url, i)        Returns:

                futures.append(future)            float: İndirme hızı (Mbps)

                    """

            # Test süresince bekle        total_bytes = 0

            time.sleep(test_duration)        start_time = time.time()

                    lock = threading.Lock()

            # Threadleri zorla bitir        

            for future in futures:        def download_worker(url: str, thread_id: int):

                future.cancel()            nonlocal total_bytes

                    try:

        elapsed_time = time.time() - start_time                headers = {

                            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36',

        if elapsed_time > 0 and total_bytes > 0:                    'Accept': '*/*',

            # Mbps hesapla                    'Accept-Encoding': 'identity',

            mbps = (total_bytes * 8) / (elapsed_time * 1_000_000)                    'Connection': 'keep-alive'

            return round(mbps, 2)                }

                        

        return 0.0                session = requests.Session()

                    session.verify = False

    def netflix_style_test(self, progress_callback=None) -> Dict[str, any]:                import urllib3

        """                urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

        Netflix Fast.com tarzı agresif hız testi                

                        with session.get(url, stream=True, timeout=15, headers=headers) as response:

        Args:                    response.raise_for_status()

            progress_callback: İlerleme callback fonksiyonu                    thread_bytes = 0

                                

        Returns:                    for chunk in response.iter_content(chunk_size=self.chunk_size):

            Dict: Test sonuçları                        current_time = time.time()

        """                        if current_time - start_time >= test_duration:

        results = {                            break

            "timestamp": time.strftime("%Y-%m-%d %H:%M:%S"),                            

            "test_type": "Netflix Style",                        if chunk:

            "ping": {},                            thread_bytes += len(chunk)

            "download_speed": 0.0                            

        }                            if thread_bytes % (1024 * 1024) == 0:

                                        with lock:

        try:                                    total_bytes += thread_bytes

            # Hızlı ping testi                                    thread_bytes = 0

            if progress_callback:                    

                progress_callback("🔍 Bağlantı kontrolü...")                    if thread_bytes > 0:

                                    with lock:

            ping_result = self.ping_test(self.ping_servers[0], count=3)                            total_bytes += thread_bytes

            results["ping"] = ping_result                            

                        except Exception as e:

            # Netflix tarzı agresif download testi                if "403" not in str(e) and "404" not in str(e):

            if progress_callback:                    print(f"Thread {thread_id} hatası: {e}")

                progress_callback("🔥 Netflix tarzı hız testi başlıyor...")        

                    selected_urls = random.sample(self.test_servers, min(8, len(self.test_servers)))

            # CDN optimized servers (Netflix benzeri)        

            cdn_servers = [        with concurrent.futures.ThreadPoolExecutor(max_workers=8) as executor:

                "https://speed.cloudflare.com/__down?bytes=104857600",  # 100MB            futures = []

                "https://bouygues.testdebit.info/100M.iso",            for i, url in enumerate(selected_urls):

                "https://speedtest.selectel.ru/100MB.bin",                future = executor.submit(download_worker, url, i)

                "https://proof.ovh.net/files/100Mb.dat",                futures.append(future)

                "https://lg-fra.fdcservers.net/100MBtest.bin",            

                "https://speed.hetzner.de/100MB.bin",            time.sleep(test_duration)

                "https://mirror.init7.net/speedtest/data/100mb.bin",            

                "http://speedtest.ftp.otenet.gr/files/test100Mb.db"            for future in futures:

            ]                future.cancel()

                    

            # Agresif test parametreleri        elapsed_time = time.time() - start_time

            total_bytes = 0        

            start_time = time.time()        if elapsed_time > 0 and total_bytes > 0:

            test_duration = 20  # Daha uzun test            mbps = (total_bytes * 8) / (elapsed_time * 1_000_000)

            lock = threading.Lock()            return round(mbps, 2)

                    

            def aggressive_download_worker(url: str, thread_id: int):        return 0.0

                nonlocal total_bytes        """

                try:        total_bytes = 0

                    headers = {        start_time = time.time()

                        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',        lock = threading.Lock()

                        'Accept': '*/*',        active_threads = []

                        'Accept-Encoding': 'identity',        

                        'Connection': 'keep-alive',        def download_worker(url: str, thread_id: int):

                        'Cache-Control': 'no-cache',            nonlocal total_bytes

                        'Pragma': 'no-cache'            try:

                    }                # Daha agresif başlık ayarları

                                    headers = {

                    session = requests.Session()                    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36',

                    session.verify = False                    'Accept': '*/*',

                                        'Accept-Encoding': 'identity',  # Sıkıştırma kapatılır

                    # Chunked reading with large chunks                    'Connection': 'keep-alive'

                    chunk_size = 128 * 1024  # 128KB chunks                }

                                    

                    while time.time() - start_time < test_duration:                # SSL doğrulamayı kapat sorunlu sunucular için

                        try:                session = requests.Session()

                            with session.get(url, stream=True, timeout=15, headers=headers) as response:                session.verify = False

                                if response.status_code == 200:                import urllib3

                                    thread_bytes = 0                urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

                                    for chunk in response.iter_content(chunk_size=chunk_size):                

                                        current_time = time.time()                with session.get(url, stream=True, timeout=15, headers=headers) as response:

                                        if current_time - start_time >= test_duration:                    response.raise_for_status()

                                            break                    thread_bytes = 0

                                                            

                                        if chunk:                    for chunk in response.iter_content(chunk_size=self.chunk_size):

                                            thread_bytes += len(chunk)                        current_time = time.time()

                                                                    if current_time - start_time >= test_duration:

                                            # Daha sık güncelleme                            break

                                            if thread_bytes % (256 * 1024) == 0:  # Her 256KB'de güncelle                            

                                                with lock:                        if chunk:

                                                    total_bytes += thread_bytes                            thread_bytes += len(chunk)

                                                    # Progress update                            

                                                    elapsed = current_time - start_time                            # Her 1MB'da bir güncelle

                                                    if elapsed > 0:                            if thread_bytes % (1024 * 1024) == 0:

                                                        current_speed = (total_bytes * 8) / (elapsed * 1_000_000)                                with lock:

                                                        if progress_callback:                                    total_bytes += thread_bytes

                                                            progress_callback(f"📡 Hız: {current_speed:.1f} Mbps | Thread {thread_id+1}")                                    thread_bytes = 0

                                                    thread_bytes = 0                    

                                                        # Kalan verileri ekle

                                    # Kalan byte'ları ekle                    if thread_bytes > 0:

                                    if thread_bytes > 0:                        with lock:

                                        with lock:                            total_bytes += thread_bytes

                                            total_bytes += thread_bytes                            

                                else:            except Exception as e:

                                    time.sleep(0.5)  # Başarısız URL için kısa bekleme                if "403" not in str(e) and "SSL" not in str(e):

                                                        print(f"Thread {thread_id} indirme hatası: {e}")

                        except Exception:        

                            time.sleep(1)  # Hata durumunda kısa bekleme        # En iyi sunucuları seç ve paralel indirme başlat

                            continue        selected_urls = random.sample(self.test_servers, min(self.max_threads, len(self.test_servers)))

                                    

                except Exception as e:        with concurrent.futures.ThreadPoolExecutor(max_workers=self.max_threads) as executor:

                    if progress_callback:            # Her thread için farklı URL

                        progress_callback(f"⚠️ Thread {thread_id} sorunu: {str(e)[:30]}")            futures = []

                        for i, url in enumerate(selected_urls):

            # 16 thread ile agresif test (Netflix benzeri)                future = executor.submit(download_worker, url, i)

            with concurrent.futures.ThreadPoolExecutor(max_workers=16) as executor:                futures.append(future)

                futures = []            

                selected_servers = random.sample(cdn_servers, min(8, len(cdn_servers)))            # Test süresince bekle

                            time.sleep(test_duration)

                # Her server için 2 thread            

                for i, url in enumerate(selected_servers):            # Threadleri zorla bitir

                    for j in range(2):            for future in futures:

                        future = executor.submit(aggressive_download_worker, url, i*2+j)                future.cancel()

                        futures.append(future)        

                        elapsed_time = time.time() - start_time

                # Test süresince bekle ve progress göster        

                sleep_time = 0        if elapsed_time > 0 and total_bytes > 0:

                while sleep_time < test_duration:            # Mbps hesapla (bit/saniye -> Mbps)

                    time.sleep(1)            mbps = (total_bytes * 8) / (elapsed_time * 1_000_000)

                    sleep_time += 1            return round(mbps, 2)

                            

                    if total_bytes > 0:        return 0.0

                        current_speed = (total_bytes * 8) / (sleep_time * 1_000_000)    

                        if progress_callback:    def upload_test(self, test_duration: int = 10) -> float:

                            progress_callback(f"🚀 Netflix Test: {current_speed:.1f} Mbps - {test_duration-sleep_time}s kaldı")        """

                        Geliştirilmiş yükleme hızı testi

                # Threadleri sonlandır        

                for future in futures:        Args:

                    future.cancel()            test_duration: Test süresi (saniye)

                        

            elapsed_time = time.time() - start_time        Returns:

                        float: Yükleme hızı (Mbps)

            if elapsed_time > 0 and total_bytes > 0:        """

                download_speed = (total_bytes * 8) / (elapsed_time * 1_000_000)        # Daha büyük test verisi (5MB)

                results["download_speed"] = round(download_speed, 2)        test_data = os.urandom(5 * 1024 * 1024)  # Random veri, sıkıştırma dirençli

                        

                if progress_callback:        # Daha güvenilir upload sunucuları

                    speed_formatted = self.format_speed(download_speed)        upload_servers = [

                    progress_callback(f"✅ Netflix Tarzı Test Tamamlandı: {speed_formatted}")            "https://httpbin.org/post",

            else:            "https://postman-echo.com/post",

                results["download_speed"] = 0.0            "https://eu.httpbin.org/post"

                if progress_callback:        ]

                    progress_callback("❌ Test başarısız oldu")        

                            total_bytes = 0

        except Exception as e:        start_time = time.time()

            if progress_callback:        lock = threading.Lock()

                progress_callback(f"❌ Test hatası: {e}")        

            print(f"Netflix test hatası: {e}")        def upload_worker(url: str, thread_id: int):

                    nonlocal total_bytes

        return results            try:

                    headers = {

    def run_full_test(self, progress_callback=None) -> Dict[str, any]:                    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36',

        """                    'Content-Type': 'application/octet-stream'

        Geliştirilmiş tam hız testi (ping, download, upload)                }

                        

        Args:                upload_count = 0

            progress_callback: İlerleme callback fonksiyonu                while time.time() - start_time < test_duration and upload_count < 10:

                                try:

        Returns:                        response = requests.post(url, data=test_data, timeout=8, headers=headers)

            Dict: Test sonuçları                        if response.status_code == 200:

        """                            with lock:

        results = {                                total_bytes += len(test_data)

            "timestamp": time.strftime("%Y-%m-%d %H:%M:%S"),                            upload_count += 1

            "ping": {},                        else:

            "download_speed": 0.0,                            break  # Sunucu sorunu varsa thread'i durdur

            "upload_speed": 0.0                    except requests.exceptions.Timeout:

        }                        break  # Timeout olursa thread'i durdur

                            except Exception:

        try:                        break

            # Ping testi - daha kapsamlı                        

            if progress_callback:            except Exception as e:

                progress_callback("🔍 Bağlantı kalitesi test ediliyor...")                print(f"Thread {thread_id} yükleme hatası: {e}")

                    

            # En iyi ping sonucunu almak için birkaç sunucuyu test et        # Paralel upload threadleri başlat

            best_ping = {"avg": float('inf')}        with concurrent.futures.ThreadPoolExecutor(max_workers=min(4, len(upload_servers))) as executor:

            for server in self.ping_servers[:2]:  # İlk 2 sunucuyu test et            futures = []

                ping_result = self.ping_test(server, count=6)  # Daha fazla ping            for i, url in enumerate(upload_servers[:4]):  # En fazla 4 thread

                if ping_result["avg"] < best_ping["avg"] and ping_result["avg"] > 0:                future = executor.submit(upload_worker, url, i)

                    best_ping = ping_result                futures.append(future)

                        

            results["ping"] = best_ping if best_ping["avg"] != float('inf') else {"min": 0, "max": 0, "avg": 0, "loss": 100}            # Test süresince bekle

                        time.sleep(test_duration)

            # İndirme hızı testi - daha uzun süre            

            if progress_callback:            # Threadleri zorla bitir

                progress_callback("⬇️ İndirme hızı ölçülüyor... (Bu işlem 15 saniye sürebilir)")            for future in futures:

                            future.cancel()

            # Önce kısa bir ısınma testi        

            warmup_speed = self.download_test(test_duration=3)        elapsed_time = time.time() - start_time

            if progress_callback:        

                progress_callback(f"🔥 Isınma testi: {self.format_speed(warmup_speed)} - Ana test başlıyor...")        if elapsed_time > 0 and total_bytes > 0:

                        # Mbps hesapla

            # Ana indirme testi            mbps = (total_bytes * 8) / (elapsed_time * 1_000_000)

            results["download_speed"] = self.download_test(test_duration=15)            return round(mbps, 2)

                    

            # Yükleme hızı testi - daha uzun süre        return 0.0

            if progress_callback:    

                progress_callback("⬆️ Yükleme hızı ölçülüyor... (Bu işlem 12 saniye sürebilir)")    def netflix_style_test(self, progress_callback=None) -> Dict[str, any]:

                    """

            results["upload_speed"] = self.upload_test(test_duration=12)        Netflix Fast.com tarzı agresif hız testi

                    

            if progress_callback:        Args:

                dl_speed = self.format_speed(results["download_speed"])            progress_callback: İlerleme callback fonksiyonu

                ul_speed = self.format_speed(results["upload_speed"])            

                progress_callback(f"✅ Test tamamlandı! İndirme: {dl_speed}, Yükleme: {ul_speed}")        Returns:

                            Dict: Test sonuçları

        except Exception as e:        """

            print(f"Test hatası: {e}")        results = {

            if progress_callback:            "timestamp": time.strftime("%Y-%m-%d %H:%M:%S"),

                progress_callback(f"❌ Hata oluştu: {e}")            "test_type": "Netflix Style",

                    "ping": {},

        return results            "download_speed": 0.0

            }

    def format_speed(self, speed_mbps: float) -> str:        

        """Hızı uygun birimde formatlar"""        try:

        if speed_mbps >= 1000:            # Hızlı ping testi

            return f"{speed_mbps/1000:.2f} Gbps"            if progress_callback:

        elif speed_mbps >= 1:                progress_callback("🔍 Bağlantı kontrolü...")

            return f"{speed_mbps:.2f} Mbps"            

        else:            ping_result = self.ping_test(self.ping_servers[0], count=3)

            return f"{speed_mbps*1000:.2f} Kbps"            results["ping"] = ping_result

            

            # Netflix tarzı agresif download testi

if __name__ == "__main__":            if progress_callback:

    # Test modülü                progress_callback("🔥 Netflix tarzı hız testi başlıyor...")

    speedtest = SpeedTest()            

    print("Hız testi başlatılıyor...")            # CDN optimized servers (Netflix benzeri)

                cdn_servers = [

    results = speedtest.run_full_test(print)                "https://speed.cloudflare.com/__down?bytes=104857600",  # 100MB

                    "https://bouygues.testdebit.info/100M.iso",

    print("\n" + "="*50)                "https://speedtest.selectel.ru/100MB.bin",

    print("HIZLI İNTERNET TESTİ SONUÇLARI")                "https://proof.ovh.net/files/100Mb.dat",

    print("="*50)                "https://lg-fra.fdcservers.net/100MBtest.bin",

    print(f"Test Tarihi: {results['timestamp']}")                "https://speed.hetzner.de/100MB.bin",

    print(f"Ping: {results['ping']['avg']:.1f} ms")                "https://mirror.init7.net/speedtest/data/100mb.bin",

    print(f"İndirme Hızı: {speedtest.format_speed(results['download_speed'])}")                "http://speedtest.ftp.otenet.gr/files/test100Mb.db"

    print(f"Yükleme Hızı: {speedtest.format_speed(results['upload_speed'])}")            ]

    print("="*50)            
            # Agresif test parametreleri
            total_bytes = 0
            start_time = time.time()
            test_duration = 20  # Daha uzun test
            lock = threading.Lock()
            
            def aggressive_download_worker(url: str, thread_id: int):
                nonlocal total_bytes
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
                    
                    # Chunked reading with large chunks
                    chunk_size = 128 * 1024  # 128KB chunks
                    
                    while time.time() - start_time < test_duration:
                        try:
                            with session.get(url, stream=True, timeout=15, headers=headers) as response:
                                if response.status_code == 200:
                                    thread_bytes = 0
                                    for chunk in response.iter_content(chunk_size=chunk_size):
                                        current_time = time.time()
                                        if current_time - start_time >= test_duration:
                                            break
                                        
                                        if chunk:
                                            thread_bytes += len(chunk)
                                            
                                            # Daha sık güncelleme
                                            if thread_bytes % (256 * 1024) == 0:  # Her 256KB'de güncelle
                                                with lock:
                                                    total_bytes += thread_bytes
                                                    # Progress update
                                                    elapsed = current_time - start_time
                                                    if elapsed > 0:
                                                        current_speed = (total_bytes * 8) / (elapsed * 1_000_000)
                                                        if progress_callback:
                                                            progress_callback(f"📡 Hız: {current_speed:.1f} Mbps | Thread {thread_id+1}")
                                                    thread_bytes = 0
                                    
                                    # Kalan byte'ları ekle
                                    if thread_bytes > 0:
                                        with lock:
                                            total_bytes += thread_bytes
                                else:
                                    time.sleep(0.5)  # Başarısız URL için kısa bekleme
                                    
                        except Exception:
                            time.sleep(1)  # Hata durumunda kısa bekleme
                            continue
                            
                except Exception as e:
                    if progress_callback:
                        progress_callback(f"⚠️ Thread {thread_id} sorunu: {str(e)[:30]}")
            
            # 16 thread ile agresif test (Netflix benzeri)
            with concurrent.futures.ThreadPoolExecutor(max_workers=16) as executor:
                futures = []
                selected_servers = random.sample(cdn_servers, min(8, len(cdn_servers)))
                
                # Her server için 2 thread
                for i, url in enumerate(selected_servers):
                    for j in range(2):
                        future = executor.submit(aggressive_download_worker, url, i*2+j)
                        futures.append(future)
                
                # Test süresince bekle ve progress göster
                sleep_time = 0
                while sleep_time < test_duration:
                    time.sleep(1)
                    sleep_time += 1
                    
                    if total_bytes > 0:
                        current_speed = (total_bytes * 8) / (sleep_time * 1_000_000)
                        if progress_callback:
                            progress_callback(f"🚀 Netflix Test: {current_speed:.1f} Mbps - {test_duration-sleep_time}s kaldı")
                
                # Threadleri sonlandır
                for future in futures:
                    future.cancel()
            
            elapsed_time = time.time() - start_time
            
            if elapsed_time > 0 and total_bytes > 0:
                download_speed = (total_bytes * 8) / (elapsed_time * 1_000_000)
                results["download_speed"] = round(download_speed, 2)
                
                if progress_callback:
                    speed_formatted = self.format_speed(download_speed)
                    progress_callback(f"✅ Netflix Tarzı Test Tamamlandı: {speed_formatted}")
            else:
                results["download_speed"] = 0.0
                if progress_callback:
                    progress_callback("❌ Test başarısız oldu")
                    
        except Exception as e:
            if progress_callback:
                progress_callback(f"❌ Test hatası: {e}")
            print(f"Netflix test hatası: {e}")
        
        return results
    
    def run_full_test(self, progress_callback=None) -> Dict[str, any]:
        """
        Geliştirilmiş tam hız testi (ping, download, upload)
        
        Args:
            progress_callback: İlerleme callback fonksiyonu
            
        Returns:
            Dict: Test sonuçları
        """
        results = {
            "timestamp": time.strftime("%Y-%m-%d %H:%M:%S"),
            "ping": {},
            "download_speed": 0.0,
            "upload_speed": 0.0
        }
        
        try:
            # Ping testi - daha kapsamlı
            if progress_callback:
                progress_callback("🔍 Bağlantı kalitesi test ediliyor...")
            
            # En iyi ping sonucunu almak için birkaç sunucuyu test et
            best_ping = {"avg": float('inf')}
            for server in self.ping_servers[:2]:  # İlk 2 sunucuyu test et
                ping_result = self.ping_test(server, count=6)  # Daha fazla ping
                if ping_result["avg"] < best_ping["avg"] and ping_result["avg"] > 0:
                    best_ping = ping_result
            
            results["ping"] = best_ping if best_ping["avg"] != float('inf') else {"min": 0, "max": 0, "avg": 0, "loss": 100}
            
            # İndirme hızı testi - daha uzun süre
            if progress_callback:
                progress_callback("⬇️ İndirme hızı ölçülüyor... (Bu işlem 15 saniye sürebilir)")
            
            # Önce kısa bir ısınma testi
            warmup_speed = self.download_test(test_duration=3)
            if progress_callback:
                progress_callback(f"🔥 Isınma testi: {self.format_speed(warmup_speed)} - Ana test başlıyor...")
            
            # Ana indirme testi
            results["download_speed"] = self.download_test(test_duration=15)
            
            # Yükleme hızı testi - daha uzun süre
            if progress_callback:
                progress_callback("⬆️ Yükleme hızı ölçülüyor... (Bu işlem 12 saniye sürebilir)")
            
            results["upload_speed"] = self.upload_test(test_duration=12)
            
            if progress_callback:
                dl_speed = self.format_speed(results["download_speed"])
                ul_speed = self.format_speed(results["upload_speed"])
                progress_callback(f"✅ Test tamamlandı! İndirme: {dl_speed}, Yükleme: {ul_speed}")
                
        except Exception as e:
            print(f"Test hatası: {e}")
            if progress_callback:
                progress_callback(f"❌ Hata oluştu: {e}")
        
        return results
    
    def format_speed(self, speed_mbps: float) -> str:
        """Hızı uygun birimde formatlar"""
        if speed_mbps >= 1000:
            return f"{speed_mbps/1000:.2f} Gbps"
        elif speed_mbps >= 1:
            return f"{speed_mbps:.2f} Mbps"
        else:
            return f"{speed_mbps*1000:.2f} Kbps"


if __name__ == "__main__":
    # Test modülü
    speedtest = SpeedTest()
    print("Hız testi başlatılıyor...")
    
    results = speedtest.run_full_test(print)
    
    print("\n" + "="*50)
    print("HIZLI İNTERNET TESTİ SONUÇLARI")
    print("="*50)
    print(f"Test Tarihi: {results['timestamp']}")
    print(f"Ping: {results['ping']['avg']:.1f} ms")
    print(f"İndirme Hızı: {speedtest.format_speed(results['download_speed'])}")
    print(f"Yükleme Hızı: {speedtest.format_speed(results['upload_speed'])}")
    print("="*50)