"""
Test Sonuçları Yönetimi Modülü
CSV export/import ve analiz fonksiyonları
"""

import csv
import json
import os
from datetime import datetime
import statistics
from typing import List, Dict, Optional


class ResultsManager:
    """Test sonuçları yönetim sınıfı"""
    
    def __init__(self, data_dir: str = None):
        if data_dir is None:
            data_dir = os.path.join(os.path.dirname(__file__), '..', 'data')
        
        self.data_dir = data_dir
        self.json_file = os.path.join(data_dir, 'test_results.json')
        self.csv_file = os.path.join(data_dir, 'test_results.csv')
        
        # Dizini oluştur
        os.makedirs(data_dir, exist_ok=True)
    
    def save_result(self, result: Dict) -> bool:
        """Tek bir test sonucunu kaydet"""
        try:
            # JSON dosyasına kaydet
            results = self.load_all_results()
            results.append(result)
            
            with open(self.json_file, 'w', encoding='utf-8') as f:
                json.dump(results, f, indent=2, ensure_ascii=False)
            
            # CSV dosyasını güncelle
            self.export_to_csv()
            
            return True
            
        except Exception as e:
            print(f"Kaydetme hatası: {e}")
            return False
    
    def load_all_results(self) -> List[Dict]:
        """Tüm test sonuçlarını yükle"""
        if not os.path.exists(self.json_file):
            return []
        
        try:
            with open(self.json_file, 'r', encoding='utf-8') as f:
                return json.load(f)
        except Exception as e:
            print(f"Yükleme hatası: {e}")
            return []
    
    def export_to_csv(self, filename: str = None) -> bool:
        """JSON verilerini CSV'ye aktar"""
        if filename is None:
            filename = self.csv_file
        
        try:
            results = self.load_all_results()
            if not results:
                return False
            
            with open(filename, 'w', newline='', encoding='utf-8') as csvfile:
                fieldnames = [
                    'timestamp', 'test_type', 'ping_avg', 'ping_min', 'ping_max', 
                    'ping_loss', 'download_speed', 'upload_speed', 'provider_percentage'
                ]
                writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
                
                # Başlık satırı
                writer.writeheader()
                
                # Veri satırları
                for result in results:
                    ping = result.get('ping', {})
                    download = result.get('download_speed', 0)
                    provider_percentage = (download / 1000) * 100 if download > 0 else 0
                    
                    row = {
                        'timestamp': result.get('timestamp', ''),
                        'test_type': result.get('test_type', 'unknown'),
                        'ping_avg': ping.get('avg', 0),
                        'ping_min': ping.get('min', 0),
                        'ping_max': ping.get('max', 0),
                        'ping_loss': ping.get('loss', 0),
                        'download_speed': download,
                        'upload_speed': result.get('upload_speed', 0),
                        'provider_percentage': provider_percentage
                    }\n                    writer.writerow(row)\n            \n            return True\n            \n        except Exception as e:\n            print(f"CSV export hatası: {e}")\n            return False\n    \n    def import_from_csv(self, filename: str) -> bool:\n        """CSV dosyasından veri içe aktar"""\n        try:\n            results = []\n            \n            with open(filename, 'r', encoding='utf-8') as csvfile:\n                reader = csv.DictReader(csvfile)\n                \n                for row in reader:\n                    result = {\n                        'timestamp': row.get('timestamp', ''),\n                        'test_type': row.get('test_type', 'unknown'),\n                        'ping': {\n                            'avg': float(row.get('ping_avg', 0)),\n                            'min': float(row.get('ping_min', 0)),\n                            'max': float(row.get('ping_max', 0)),\n                            'loss': float(row.get('ping_loss', 0))\n                        },\n                        'download_speed': float(row.get('download_speed', 0)),\n                        'upload_speed': float(row.get('upload_speed', 0))\n                    }\n                    results.append(result)\n            \n            # JSON dosyasına kaydet\n            with open(self.json_file, 'w', encoding='utf-8') as f:\n                json.dump(results, f, indent=2, ensure_ascii=False)\n            \n            return True\n            \n        except Exception as e:\n            print(f"CSV import hatası: {e}")\n            return False\n    \n    def get_statistics(self) -> Dict:\n        """Test sonuçları istatistikleri"""\n        results = self.load_all_results()\n        if not results:\n            return {}\n        \n        # Verileri ayıkla\n        pings = [r.get('ping', {}).get('avg', 0) for r in results if r.get('ping', {}).get('avg', 0) > 0]\n        downloads = [r.get('download_speed', 0) for r in results if r.get('download_speed', 0) > 0]\n        uploads = [r.get('upload_speed', 0) for r in results if r.get('upload_speed', 0) > 0]\n        \n        stats = {\n            'total_tests': len(results),\n            'date_range': {\n                'first': results[0].get('timestamp', '') if results else '',\n                'last': results[-1].get('timestamp', '') if results else ''\n            }\n        }\n        \n        # Ping istatistikleri\n        if pings:\n            stats['ping'] = {\n                'avg': statistics.mean(pings),\n                'min': min(pings),\n                'max': max(pings),\n                'median': statistics.median(pings)\n            }\n        \n        # İndirme hızı istatistikleri\n        if downloads:\n            stats['download'] = {\n                'avg': statistics.mean(downloads),\n                'min': min(downloads),\n                'max': max(downloads),\n                'median': statistics.median(downloads),\n                'provider_avg_percentage': (statistics.mean(downloads) / 1000) * 100\n            }\n        \n        # Yükleme hızı istatistikleri\n        if uploads:\n            stats['upload'] = {\n                'avg': statistics.mean(uploads),\n                'min': min(uploads),\n                'max': max(uploads),\n                'median': statistics.median(uploads)\n            }\n        \n        return stats\n    \n    def get_recent_results(self, count: int = 10) -> List[Dict]:\n        """Son N test sonucunu getir"""\n        results = self.load_all_results()\n        return results[-count:] if len(results) > count else results\n    \n    def get_best_results(self) -> Dict:\n        """En iyi test sonuçlarını getir"""\n        results = self.load_all_results()\n        if not results:\n            return {}\n        \n        best = {\n            'best_ping': None,\n            'best_download': None,\n            'best_upload': None\n        }\n        \n        # En iyi ping (en düşük)\n        valid_pings = [(r, r.get('ping', {}).get('avg', float('inf'))) \n                      for r in results if r.get('ping', {}).get('avg', 0) > 0]\n        if valid_pings:\n            best['best_ping'] = min(valid_pings, key=lambda x: x[1])[0]\n        \n        # En iyi indirme hızı (en yüksek)\n        valid_downloads = [(r, r.get('download_speed', 0)) \n                          for r in results if r.get('download_speed', 0) > 0]\n        if valid_downloads:\n            best['best_download'] = max(valid_downloads, key=lambda x: x[1])[0]\n        \n        # En iyi yükleme hızı (en yüksek)\n        valid_uploads = [(r, r.get('upload_speed', 0)) \n                        for r in results if r.get('upload_speed', 0) > 0]\n        if valid_uploads:\n            best['best_upload'] = max(valid_uploads, key=lambda x: x[1])[0]\n        \n        return best\n    \n    def delete_result(self, index: int) -> bool:\n        """Belirli bir test sonucunu sil"""\n        try:\n            results = self.load_all_results()\n            if 0 <= index < len(results):\n                results.pop(index)\n                \n                with open(self.json_file, 'w', encoding='utf-8') as f:\n                    json.dump(results, f, indent=2, ensure_ascii=False)\n                \n                # CSV'yi güncelle\n                self.export_to_csv()\n                return True\n            \n            return False\n            \n        except Exception as e:\n            print(f"Silme hatası: {e}")\n            return False\n    \n    def clear_all_results(self) -> bool:\n        """Tüm test sonuçlarını temizle"""\n        try:\n            # JSON dosyasını temizle\n            with open(self.json_file, 'w', encoding='utf-8') as f:\n                json.dump([], f)\n            \n            # CSV dosyasını sil\n            if os.path.exists(self.csv_file):\n                os.remove(self.csv_file)\n            \n            return True\n            \n        except Exception as e:\n            print(f"Temizleme hatası: {e}")\n            return False\n    \n    def generate_report(self) -> str:\n        """Detaylı rapor oluştur"""\n        stats = self.get_statistics()\n        best = self.get_best_results()\n        \n        if not stats:\n            return "Henüz test verisi bulunmuyor."\n        \n        report = []\n        report.append("="*60)\n        report.append("           İNTERNET HIZI TESTİ RAPORU")\n        report.append("="*60)\n        \n        # Genel bilgiler\n        report.append(f"\\nToplam Test Sayısı: {stats['total_tests']}")\n        if stats.get('date_range'):\n            report.append(f"İlk Test: {stats['date_range']['first']}")\n            report.append(f"Son Test: {stats['date_range']['last']}")\n        \n        # Ping istatistikleri\n        if stats.get('ping'):\n            report.append("\\n📡 PING İSTATİSTİKLERİ:")\n            report.append(f"   Ortalama: {stats['ping']['avg']:.1f} ms")\n            report.append(f"   En İyi: {stats['ping']['min']:.1f} ms")\n            report.append(f"   En Kötü: {stats['ping']['max']:.1f} ms")\n            report.append(f"   Medyan: {stats['ping']['median']:.1f} ms")\n        \n        # İndirme hızı istatistikleri\n        if stats.get('download'):\n            report.append("\\n⬇️  İNDİRME HIZI İSTATİSTİKLERİ:")\n            report.append(f"   Ortalama: {stats['download']['avg']:.2f} Mbps")\n            report.append(f"   En İyi: {stats['download']['max']:.2f} Mbps")\n            report.append(f"   En Kötü: {stats['download']['min']:.2f} Mbps")\n            report.append(f"   Medyan: {stats['download']['median']:.2f} Mbps")\n            report.append(f"   Sağlayıcı İddiası Oranı: %{stats['download']['provider_avg_percentage']:.1f}")\n        \n        # Yükleme hızı istatistikleri\n        if stats.get('upload'):\n            report.append("\\n⬆️  YÜKLEME HIZI İSTATİSTİKLERİ:")\n            report.append(f"   Ortalama: {stats['upload']['avg']:.2f} Mbps")\n            report.append(f"   En İyi: {stats['upload']['max']:.2f} Mbps")\n            report.append(f"   En Kötü: {stats['upload']['min']:.2f} Mbps")\n            report.append(f"   Medyan: {stats['upload']['median']:.2f} Mbps")\n        \n        # En iyi sonuçlar\n        if best.get('best_download'):\n            report.append("\\n🏆 EN İYİ SONUÇLAR:")\n            \n            if best.get('best_ping'):\n                ping_val = best['best_ping'].get('ping', {}).get('avg', 0)\n                ping_date = best['best_ping'].get('timestamp', '')\n                report.append(f"   En İyi Ping: {ping_val:.1f} ms ({ping_date})")\n            \n            if best.get('best_download'):\n                dl_val = best['best_download'].get('download_speed', 0)\n                dl_date = best['best_download'].get('timestamp', '')\n                report.append(f"   En İyi İndirme: {dl_val:.2f} Mbps ({dl_date})")\n            \n            if best.get('best_upload'):\n                ul_val = best['best_upload'].get('upload_speed', 0)\n                ul_date = best['best_upload'].get('timestamp', '')\n                report.append(f"   En İyi Yükleme: {ul_val:.2f} Mbps ({ul_date})")\n        \n        report.append("\\n" + "="*60)\n        \n        return "\\n".join(report)\n\n\nif __name__ == "__main__":\n    # Test kodu\n    manager = ResultsManager()\n    \n    # Örnek test sonucu\n    test_result = {\n        'timestamp': datetime.now().strftime("%Y-%m-%d %H:%M:%S"),\n        'test_type': 'full',\n        'ping': {'avg': 25.5, 'min': 20.1, 'max': 30.8, 'loss': 0},\n        'download_speed': 850.75,\n        'upload_speed': 45.20\n    }\n    \n    # Kaydet\n    if manager.save_result(test_result):\n        print("✅ Test sonucu kaydedildi")\n    \n    # İstatistikleri göster\n    print(manager.generate_report())