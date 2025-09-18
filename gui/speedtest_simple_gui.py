#!/usr/bin/env python3
"""
Basit Grafik Arayüzlü İnternet Hız Testi Uygulaması
"""

import sys
import os
import tkinter as tk
from tkinter import ttk, messagebox
import threading
import json
from datetime import datetime

# Ana modülü import et
sys.path.append(os.path.join(os.path.dirname(__file__), '..', 'src'))
from speedtest_core import SpeedTest


class SimpleSpeedTestGUI:
    """Basit grafik arayüzlü speedtest uygulaması"""
    
    def __init__(self):
        self.root = tk.Tk()
        self.speedtest = SpeedTest()
        self.results_file = os.path.join(os.path.dirname(__file__), '..', 'data', 'test_results.json')
        self.is_testing = False
        self.current_results = None
        
        self.setup_ui()
        
    def setup_ui(self):
        """Kullanıcı arayüzünü hazırla"""
        self.root.title("🚀 Hızlı İnternet Hızı Testi")
        self.root.geometry("600x500")
        self.root.resizable(True, True)
        
        # Ana frame
        main_frame = ttk.Frame(self.root, padding="20")
        main_frame.pack(fill=tk.BOTH, expand=True)
        
        # Başlık
        title_label = ttk.Label(main_frame, text="🚀 HIZLI İNTERNET HIZI TESTİ", 
                               font=('Arial', 16, 'bold'))
        title_label.pack(pady=(0, 10))
        
        subtitle_label = ttk.Label(main_frame, text="1000 Mbps sağlayıcı iddiasını test edelim!", 
                                  font=('Arial', 10))
        subtitle_label.pack(pady=(0, 20))
        
        # Test butonları
        button_frame = ttk.Frame(main_frame)
        button_frame.pack(pady=(0, 20))
        
        self.quick_btn = ttk.Button(button_frame, text="⚡ Hızlı Test (8 saniye)", 
                                   command=self.run_quick_test, width=20)
        self.quick_btn.pack(side=tk.LEFT, padx=(0, 10))
        
        self.full_btn = ttk.Button(button_frame, text="🎯 Tam Test (45 saniye)", 
                                  command=self.run_full_test, width=20)
        self.full_btn.pack(side=tk.LEFT, padx=(10, 0))
        
        # Progress
        self.progress_var = tk.StringVar(value="Test başlatmak için bir buton seçin")
        progress_label = ttk.Label(main_frame, textvariable=self.progress_var)
        progress_label.pack(pady=(0, 10))
        
        self.progress_bar = ttk.Progressbar(main_frame, mode='indeterminate', length=400)
        self.progress_bar.pack(pady=(0, 20))
        
        # Sonuçlar
        results_frame = ttk.LabelFrame(main_frame, text="📊 Test Sonuçları", padding="15")
        results_frame.pack(fill=tk.X, pady=(0, 20))
        
        # Ping
        ping_frame = ttk.Frame(results_frame)
        ping_frame.pack(fill=tk.X, pady=5)
        ttk.Label(ping_frame, text="📡 Ping:", font=('Arial', 10, 'bold')).pack(side=tk.LEFT)
        self.ping_var = tk.StringVar(value="-- ms")
        ttk.Label(ping_frame, textvariable=self.ping_var, font=('Arial', 12)).pack(side=tk.RIGHT)
        
        # İndirme
        download_frame = ttk.Frame(results_frame)
        download_frame.pack(fill=tk.X, pady=5)
        ttk.Label(download_frame, text="⬇️  İndirme:", font=('Arial', 10, 'bold')).pack(side=tk.LEFT)
        self.download_var = tk.StringVar(value="-- Mbps")
        ttk.Label(download_frame, textvariable=self.download_var, font=('Arial', 12, 'bold'), 
                 foreground='blue').pack(side=tk.RIGHT)
        
        # Yükleme
        upload_frame = ttk.Frame(results_frame)
        upload_frame.pack(fill=tk.X, pady=5)
        ttk.Label(upload_frame, text="⬆️  Yükleme:", font=('Arial', 10, 'bold')).pack(side=tk.LEFT)
        self.upload_var = tk.StringVar(value="-- Mbps")
        ttk.Label(upload_frame, textvariable=self.upload_var, font=('Arial', 12, 'bold'), 
                 foreground='green').pack(side=tk.RIGHT)
        
        # Karşılaştırma
        comparison_frame = ttk.Frame(results_frame)
        comparison_frame.pack(fill=tk.X, pady=5)
        ttk.Label(comparison_frame, text="📊 Sağlayıcı İddiası:", font=('Arial', 10, 'bold')).pack(side=tk.LEFT)
        self.comparison_var = tk.StringVar(value="--")
        ttk.Label(comparison_frame, textvariable=self.comparison_var, font=('Arial', 12)).pack(side=tk.RIGHT)
        
        # Alt butonlar
        bottom_frame = ttk.Frame(main_frame)
        bottom_frame.pack(pady=(0, 10))
        
        self.save_btn = ttk.Button(bottom_frame, text="💾 Kaydet", 
                                  command=self.save_results, state='disabled')
        self.save_btn.pack(side=tk.LEFT, padx=(0, 10))
        
        self.history_btn = ttk.Button(bottom_frame, text="📈 Geçmiş", 
                                     command=self.show_history)
        self.history_btn.pack(side=tk.LEFT, padx=10)
        
    def update_progress(self, message):
        """İlerleme mesajını güncelle"""
        self.progress_var.set(message)
        self.root.update()
        
    def start_test_ui(self):
        """Test başlangıç UI güncellemeleri"""
        self.is_testing = True
        self.quick_btn.config(state='disabled')
        self.full_btn.config(state='disabled')
        self.save_btn.config(state='disabled')
        self.progress_bar.start()
        
        # Sonuçları temizle
        self.ping_var.set("-- ms")
        self.download_var.set("-- Mbps")
        self.upload_var.set("-- Mbps")
        self.comparison_var.set("--")
        
    def end_test_ui(self):
        """Test bitiş UI güncellemeleri"""
        self.is_testing = False
        self.quick_btn.config(state='normal')
        self.full_btn.config(state='normal')
        self.save_btn.config(state='normal')
        self.progress_bar.stop()
        self.progress_var.set("Test tamamlandı!")
        
    def run_quick_test(self):
        """Hızlı test çalıştır"""
        if self.is_testing:
            return
            
        def test_thread():
            try:
                self.start_test_ui()
                
                # Ping testi
                self.update_progress("Ping testi yapılıyor...")
                ping_result = self.speedtest.ping_test()
                self.ping_var.set(f"{ping_result['avg']:.1f} ms")
                
                # İndirme testi - daha uzun süre
                self.update_progress("İndirme hızı test ediliyor... (8 saniye)")
                download_speed = self.speedtest.download_test(test_duration=8)
                self.download_var.set(self.speedtest.format_speed(download_speed))
                
                # Sonuçları hazırla
                self.current_results = {
                    'timestamp': datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                    'test_type': 'quick',
                    'ping': ping_result,
                    'download_speed': download_speed,
                    'upload_speed': 0
                }
                
                # Karşılaştırma yap
                if download_speed > 0:
                    percentage = (download_speed / 1000) * 100
                    self.comparison_var.set(f"%{percentage:.1f}")
                
                self.end_test_ui()
                
            except Exception as e:
                self.end_test_ui()
                messagebox.showerror("Hata", f"Test sırasında hata oluştu: {e}")
                
        threading.Thread(target=test_thread, daemon=True).start()
        
    def run_full_test(self):
        """Tam test çalıştır"""
        if self.is_testing:
            return
            
        def test_thread():
            try:
                self.start_test_ui()
                
                # Tam test
                self.current_results = self.speedtest.run_full_test(self.update_progress)
                
                # Sonuçları göster
                ping = self.current_results.get('ping', {})
                self.ping_var.set(f"{ping.get('avg', 0):.1f} ms")
                
                download = self.current_results.get('download_speed', 0)
                self.download_var.set(self.speedtest.format_speed(download))
                
                upload = self.current_results.get('upload_speed', 0)
                self.upload_var.set(self.speedtest.format_speed(upload))
                
                # Karşılaştırma
                if download > 0:
                    percentage = (download / 1000) * 100
                    self.comparison_var.set(f"%{percentage:.1f}")
                
                self.end_test_ui()
                
            except Exception as e:
                self.end_test_ui()
                messagebox.showerror("Hata", f"Test sırasında hata oluştu: {e}")
                
        threading.Thread(target=test_thread, daemon=True).start()
        
    def save_results(self):
        """Test sonuçlarını kaydet"""
        if not self.current_results:
            messagebox.showwarning("Uyarı", "Kaydedilecek test sonucu yok!")
            return
            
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
            all_results.append(self.current_results)
            
            # Dosyaya kaydet
            with open(self.results_file, 'w', encoding='utf-8') as f:
                json.dump(all_results, f, indent=2, ensure_ascii=False)
                
            messagebox.showinfo("Başarılı", "Test sonuçları başarıyla kaydedildi!")
            
        except Exception as e:
            messagebox.showerror("Hata", f"Kaydetme hatası: {e}")
            
    def show_history(self):
        """Test geçmişini göster"""
        try:
            if not os.path.exists(self.results_file):
                messagebox.showinfo("Bilgi", "Henüz test geçmişi bulunmuyor.")
                return
            
            with open(self.results_file, 'r', encoding='utf-8') as f:
                all_results = json.load(f)
            
            if not all_results:
                messagebox.showinfo("Bilgi", "Test geçmişi boş.")
                return
            
            # Yeni pencere
            history_window = tk.Toplevel(self.root)
            history_window.title("📈 Test Geçmişi")
            history_window.geometry("700x400")
            
            # Treeview
            columns = ('Tarih', 'Tür', 'Ping', 'İndirme', 'Yükleme', 'Oran')
            tree = ttk.Treeview(history_window, columns=columns, show='headings', height=15)
            
            # Sütun başlıkları
            for col in columns:
                tree.heading(col, text=col)
                tree.column(col, width=100)
            
            # Verileri ekle
            for result in all_results[-20:]:  # Son 20 test
                ping = result.get('ping', {}).get('avg', 0)
                download = result.get('download_speed', 0)
                upload = result.get('upload_speed', 0)
                percentage = (download / 1000) * 100 if download > 0 else 0
                
                tree.insert('', tk.END, values=(
                    result.get('timestamp', 'Bilinmiyor'),
                    result.get('test_type', 'unknown').upper(),
                    f"{ping:.1f}",
                    self.speedtest.format_speed(download),
                    self.speedtest.format_speed(upload) if upload > 0 else "--",
                    f"%{percentage:.1f}"
                ))
            
            # Scrollbar
            scrollbar = ttk.Scrollbar(history_window, orient=tk.VERTICAL, command=tree.yview)
            tree.configure(yscrollcommand=scrollbar.set)
            
            tree.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=10, pady=10)
            scrollbar.pack(side=tk.RIGHT, fill=tk.Y, pady=10)
            
        except Exception as e:
            messagebox.showerror("Hata", f"Geçmiş gösterme hatası: {e}")
            
    def run(self):
        """Uygulamayı çalıştır"""
        self.root.mainloop()


def main():
    """Ana fonksiyon"""
    try:
        app = SimpleSpeedTestGUI()
        app.run()
    except Exception as e:
        messagebox.showerror("Hata", f"Uygulama başlatma hatası: {e}")


if __name__ == "__main__":
    main()