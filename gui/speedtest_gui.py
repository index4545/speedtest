#!/usr/bin/env python3
"""
Grafik Arayüzlü İnternet Hız Testi Uygulaması
Tkinter kullanarak geliştirilmiş modern GUI
"""

import sys
import os
import tkinter as tk
from tkinter import ttk, messagebox, filedialog
import threading
import json
from datetime import datetime
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
import matplotlib.dates as mdates
from datetime import datetime

# Ana modülü import et
sys.path.append(os.path.join(os.path.dirname(__file__), '..', 'src'))
from speedtest_core import SpeedTest


class SpeedTestGUI:
    """Grafik arayüzlü speedtest uygulaması"""
    
    def __init__(self):
        self.root = tk.Tk()
        self.speedtest = SpeedTest()
        self.results_file = os.path.join(os.path.dirname(__file__), '..', 'data', 'test_results.json')
        self.is_testing = False
        
        self.setup_ui()
        self.load_history()
        
    def setup_ui(self):
        """Kullanıcı arayüzünü hazırla"""
        self.root.title("🚀 Hızlı İnternet Hızı Testi")
        self.root.geometry("800x700")
        self.root.resizable(True, True)
        
        # Ana stil
        style = ttk.Style()
        style.theme_use('clam')
        
        # Ana frame
        main_frame = ttk.Frame(self.root, padding="20")
        main_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        # Grid ağırlıkları
        self.root.columnconfigure(0, weight=1)
        self.root.rowconfigure(0, weight=1)
        main_frame.columnconfigure(1, weight=1)
        
        # Başlık
        title_label = ttk.Label(main_frame, text="🚀 HIZLI İNTERNET HIZI TESTİ", 
                               font=('Arial', 16, 'bold'))
        title_label.grid(row=0, column=0, columnspan=3, pady=(0, 20))
        
        subtitle_label = ttk.Label(main_frame, text="1000 Mbps sağlayıcı iddiasını test edelim!", 
                                  font=('Arial', 10))
        subtitle_label.grid(row=1, column=0, columnspan=3, pady=(0, 20))
        
        # Test butonları
        button_frame = ttk.Frame(main_frame)
        button_frame.grid(row=2, column=0, columnspan=3, pady=(0, 20), sticky=(tk.W, tk.E))
        button_frame.columnconfigure(0, weight=1)
        button_frame.columnconfigure(1, weight=1)
        
        self.quick_btn = ttk.Button(button_frame, text="⚡ Hızlı Test", 
                                   command=self.run_quick_test, style='Accent.TButton')
        self.quick_btn.grid(row=0, column=0, padx=(0, 10), sticky=(tk.W, tk.E))
        
        self.full_btn = ttk.Button(button_frame, text="🎯 Tam Test", 
                                  command=self.run_full_test, style='Accent.TButton')
        self.full_btn.grid(row=0, column=1, padx=(10, 0), sticky=(tk.W, tk.E))
        
        # Progress bar
        self.progress_var = tk.StringVar(value="Test başlatmak için bir buton seçin")
        progress_label = ttk.Label(main_frame, textvariable=self.progress_var)
        progress_label.grid(row=3, column=0, columnspan=3, pady=(0, 10))
        
        self.progress_bar = ttk.Progressbar(main_frame, mode='indeterminate')
        self.progress_bar.grid(row=4, column=0, columnspan=3, sticky=(tk.W, tk.E), pady=(0, 20))
        
        # Sonuçlar frame'i
        results_frame = ttk.LabelFrame(main_frame, text="📊 Test Sonuçları", padding="15")
        results_frame.grid(row=5, column=0, columnspan=3, sticky=(tk.W, tk.E), pady=(0, 20))
        results_frame.columnconfigure(1, weight=1)
        
        # Ping sonucu
        ttk.Label(results_frame, text="📡 Ping:", font=('Arial', 10, 'bold')).grid(row=0, column=0, sticky=tk.W, pady=5)
        self.ping_var = tk.StringVar(value="-- ms")
        ttk.Label(results_frame, textvariable=self.ping_var, font=('Arial', 12)).grid(row=0, column=1, sticky=tk.W, padx=(10, 0), pady=5)
        
        # İndirme hızı
        ttk.Label(results_frame, text="⬇️  İndirme:", font=('Arial', 10, 'bold')).grid(row=1, column=0, sticky=tk.W, pady=5)
        self.download_var = tk.StringVar(value="-- Mbps")
        ttk.Label(results_frame, textvariable=self.download_var, font=('Arial', 12, 'bold'), 
                 foreground='blue').grid(row=1, column=1, sticky=tk.W, padx=(10, 0), pady=5)
        
        # Yükleme hızı
        ttk.Label(results_frame, text="⬆️  Yükleme:", font=('Arial', 10, 'bold')).grid(row=2, column=0, sticky=tk.W, pady=5)
        self.upload_var = tk.StringVar(value="-- Mbps")
        ttk.Label(results_frame, textvariable=self.upload_var, font=('Arial', 12, 'bold'), 
                 foreground='green').grid(row=2, column=1, sticky=tk.W, padx=(10, 0), pady=5)
        
        # Sağlayıcı karşılaştırması
        ttk.Label(results_frame, text="📊 Sağlayıcı İddiası:", font=('Arial', 10, 'bold')).grid(row=3, column=0, sticky=tk.W, pady=5)
        self.comparison_var = tk.StringVar(value="--")
        ttk.Label(results_frame, textvariable=self.comparison_var, font=('Arial', 12)).grid(row=3, column=1, sticky=tk.W, padx=(10, 0), pady=5)\n        \n        # Alt butonlar\n        bottom_frame = ttk.Frame(main_frame)\n        bottom_frame.grid(row=6, column=0, columnspan=3, pady=(0, 10), sticky=(tk.W, tk.E))\n        bottom_frame.columnconfigure(0, weight=1)\n        bottom_frame.columnconfigure(1, weight=1)\n        bottom_frame.columnconfigure(2, weight=1)\n        \n        self.save_btn = ttk.Button(bottom_frame, text="💾 Kaydet", \n                                  command=self.save_current_results, state='disabled')\n        self.save_btn.grid(row=0, column=0, padx=(0, 5), sticky=(tk.W, tk.E))\n        \n        self.history_btn = ttk.Button(bottom_frame, text="📈 Geçmiş", \n                                     command=self.show_history_window)\n        self.history_btn.grid(row=0, column=1, padx=5, sticky=(tk.W, tk.E))\n        \n        self.export_btn = ttk.Button(bottom_frame, text="📤 Dışa Aktar", \n                                    command=self.export_results)\n        self.export_btn.grid(row=0, column=2, padx=(5, 0), sticky=(tk.W, tk.E))\n        \n        # Son test sonuçları\n        self.current_results = None\n        \n    def update_progress(self, message):\n        """İlerleme mesajını güncelle"""\n        self.progress_var.set(message)\n        self.root.update()\n        \n    def start_test_ui(self):\n        """Test başlangıç UI güncellemeleri"""\n        self.is_testing = True\n        self.quick_btn.config(state='disabled')\n        self.full_btn.config(state='disabled')\n        self.save_btn.config(state='disabled')\n        self.progress_bar.start()\n        \n        # Sonuçları temizle\n        self.ping_var.set("-- ms")\n        self.download_var.set("-- Mbps")\n        self.upload_var.set("-- Mbps")\n        self.comparison_var.set("--")\n        \n    def end_test_ui(self):\n        """Test bitiş UI güncellemeleri"""\n        self.is_testing = False\n        self.quick_btn.config(state='normal')\n        self.full_btn.config(state='normal')\n        self.save_btn.config(state='normal')\n        self.progress_bar.stop()\n        self.progress_var.set("Test tamamlandı!")\n        \n    def run_quick_test(self):\n        """Hızlı test çalıştır"""\n        if self.is_testing:\n            return\n            \n        def test_thread():\n            try:\n                self.start_test_ui()\n                \n                # Ping testi\n                self.update_progress("Ping testi yapılıyor...")\n                ping_result = self.speedtest.ping_test()\n                self.ping_var.set(f"{ping_result['avg']:.1f} ms")\n                \n                # İndirme testi\n                self.update_progress("İndirme hızı test ediliyor...")\n                download_speed = self.speedtest.download_test(test_duration=5)\n                self.download_var.set(self.speedtest.format_speed(download_speed))\n                \n                # Sonuçları hazırla\n                self.current_results = {\n                    'timestamp': datetime.now().strftime("%Y-%m-%d %H:%M:%S"),\n                    'test_type': 'quick',\n                    'ping': ping_result,\n                    'download_speed': download_speed,\n                    'upload_speed': 0\n                }\n                \n                # Karşılaştırma yap\n                if download_speed > 0:\n                    percentage = (download_speed / 1000) * 100\n                    self.comparison_var.set(f"%{percentage:.1f} ({self.speedtest.format_speed(download_speed)}/1000 Mbps)")\n                \n                self.end_test_ui()\n                \n            except Exception as e:\n                self.end_test_ui()\n                messagebox.showerror("Hata", f"Test sırasında hata oluştu: {e}")\n                \n        threading.Thread(target=test_thread, daemon=True).start()\n        \n    def run_full_test(self):\n        """Tam test çalıştır"""\n        if self.is_testing:\n            return\n            \n        def test_thread():\n            try:\n                self.start_test_ui()\n                \n                # Tam test\n                self.current_results = self.speedtest.run_full_test(self.update_progress)\n                \n                # Sonuçları göster\n                ping = self.current_results.get('ping', {})\n                self.ping_var.set(f"{ping.get('avg', 0):.1f} ms")\n                \n                download = self.current_results.get('download_speed', 0)\n                self.download_var.set(self.speedtest.format_speed(download))\n                \n                upload = self.current_results.get('upload_speed', 0)\n                self.upload_var.set(self.speedtest.format_speed(upload))\n                \n                # Karşılaştırma\n                if download > 0:\n                    percentage = (download / 1000) * 100\n                    self.comparison_var.set(f"%{percentage:.1f} ({self.speedtest.format_speed(download)}/1000 Mbps)")\n                \n                self.end_test_ui()\n                \n            except Exception as e:\n                self.end_test_ui()\n                messagebox.showerror("Hata", f"Test sırasında hata oluştu: {e}")\n                \n        threading.Thread(target=test_thread, daemon=True).start()\n        \n    def save_current_results(self):\n        """Mevcut test sonuçlarını kaydet"""\n        if not self.current_results:\n            messagebox.showwarning("Uyarı", "Kaydedilecek test sonucu yok!")\n            return\n            \n        try:\n            # Dizini oluştur\n            os.makedirs(os.path.dirname(self.results_file), exist_ok=True)\n            \n            # Mevcut sonuçları oku\n            if os.path.exists(self.results_file):\n                with open(self.results_file, 'r', encoding='utf-8') as f:\n                    all_results = json.load(f)\n            else:\n                all_results = []\n            \n            # Yeni sonucu ekle\n            all_results.append(self.current_results)\n            \n            # Dosyaya kaydet\n            with open(self.results_file, 'w', encoding='utf-8') as f:\n                json.dump(all_results, f, indent=2, ensure_ascii=False)\n                \n            messagebox.showinfo("Başarılı", "Test sonuçları başarıyla kaydedildi!")\n            self.load_history()  # Geçmişi yenile\n            \n        except Exception as e:\n            messagebox.showerror("Hata", f"Kaydetme hatası: {e}")\n            \n    def load_history(self):\n        """Test geçmişini yükle"""\n        self.history_data = []\n        try:\n            if os.path.exists(self.results_file):\n                with open(self.results_file, 'r', encoding='utf-8') as f:\n                    self.history_data = json.load(f)\n        except Exception as e:\n            print(f"Geçmiş yükleme hatası: {e}")\n            \n    def show_history_window(self):\n        """Geçmiş sonuçları penceresi"""\n        if not self.history_data:\n            messagebox.showinfo("Bilgi", "Henüz test geçmişi bulunmuyor.")\n            return\n            \n        # Yeni pencere\n        history_window = tk.Toplevel(self.root)\n        history_window.title("📈 Test Geçmişi")\n        history_window.geometry("900x600")\n        \n        # Notebook widget (sekmeler)\n        notebook = ttk.Notebook(history_window)\n        notebook.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)\n        \n        # Tablo sekmesi\n        table_frame = ttk.Frame(notebook)\n        notebook.add(table_frame, text="📋 Tablo")\n        \n        # Treeview (tablo)\n        columns = ('Tarih', 'Tür', 'Ping', 'İndirme', 'Yükleme', 'Oran')\n        tree = ttk.Treeview(table_frame, columns=columns, show='headings', height=15)\n        \n        # Sütun başlıkları\n        tree.heading('Tarih', text='Tarih')\n        tree.heading('Tür', text='Test Türü')\n        tree.heading('Ping', text='Ping (ms)')\n        tree.heading('İndirme', text='İndirme')\n        tree.heading('Yükleme', text='Yükleme')\n        tree.heading('Oran', text='Sağlayıcı Oranı')\n        \n        # Sütun genişlikleri\n        tree.column('Tarih', width=150)\n        tree.column('Tür', width=80)\n        tree.column('Ping', width=80)\n        tree.column('İndirme', width=100)\n        tree.column('Yükleme', width=100)\n        tree.column('Oran', width=120)\n        \n        # Verileri ekle\n        for result in self.history_data:\n            ping = result.get('ping', {}).get('avg', 0)\n            download = result.get('download_speed', 0)\n            upload = result.get('upload_speed', 0)\n            percentage = (download / 1000) * 100 if download > 0 else 0\n            \n            tree.insert('', tk.END, values=(\n                result.get('timestamp', 'Bilinmiyor'),\n                result.get('test_type', 'unknown').upper(),\n                f"{ping:.1f}",\n                self.speedtest.format_speed(download),\n                self.speedtest.format_speed(upload) if upload > 0 else "--",\n                f"%{percentage:.1f}"\n            ))\n        \n        # Scrollbar\n        scrollbar = ttk.Scrollbar(table_frame, orient=tk.VERTICAL, command=tree.yview)\n        tree.configure(yscrollcommand=scrollbar.set)\n        \n        tree.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)\n        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)\n        \n        # Grafik sekmesi\n        try:\n            chart_frame = ttk.Frame(notebook)\n            notebook.add(chart_frame, text="📊 Grafik")\n            \n            # Matplotlib figürü\n            fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(10, 8))\n            \n            # Tarih ve hız verilerini hazırla\n            dates = []\n            download_speeds = []\n            upload_speeds = []\n            \n            for result in self.history_data[-20:]:  # Son 20 test\n                try:\n                    date = datetime.strptime(result.get('timestamp', ''), "%Y-%m-%d %H:%M:%S")\n                    dates.append(date)\n                    download_speeds.append(result.get('download_speed', 0))\n                    upload_speeds.append(result.get('upload_speed', 0))\n                except:\n                    continue\n            \n            if dates:\n                # İndirme hızı grafiği\n                ax1.plot(dates, download_speeds, marker='o', color='blue', linewidth=2, markersize=6)\n                ax1.axhline(y=1000, color='red', linestyle='--', label='Sağlayıcı İddiası (1000 Mbps)')\n                ax1.set_title('İndirme Hızı Geçmişi', fontsize=14, fontweight='bold')\n                ax1.set_ylabel('Hız (Mbps)')\n                ax1.grid(True, alpha=0.3)\n                ax1.legend()\n                \n                # Yükleme hızı grafiği\n                ax2.plot(dates, upload_speeds, marker='s', color='green', linewidth=2, markersize=6)\n                ax2.set_title('Yükleme Hızı Geçmişi', fontsize=14, fontweight='bold')\n                ax2.set_ylabel('Hız (Mbps)')\n                ax2.set_xlabel('Tarih')\n                ax2.grid(True, alpha=0.3)\n                \n                # Tarih formatı\n                ax1.xaxis.set_major_formatter(mdates.DateFormatter('%d/%m %H:%M'))\n                ax2.xaxis.set_major_formatter(mdates.DateFormatter('%d/%m %H:%M'))\n                plt.setp(ax1.xaxis.get_majorticklabels(), rotation=45)\n                plt.setp(ax2.xaxis.get_majorticklabels(), rotation=45)\n            \n            plt.tight_layout()\n            \n            # Tkinter'a ekle\n            canvas = FigureCanvasTkAgg(fig, chart_frame)\n            canvas.draw()\n            canvas.get_tk_widget().pack(fill=tk.BOTH, expand=True)\n            \n        except ImportError:\n            # Matplotlib yoksa grafik sekmesini ekleme\n            pass\n            \n    def export_results(self):\n        """Sonuçları CSV olarak dışa aktar"""\n        if not self.history_data:\n            messagebox.showinfo("Bilgi", "Dışa aktarılacak veri yok.")\n            return\n            \n        try:\n            filename = filedialog.asksaveasfilename(\n                defaultextension=".csv",\n                filetypes=[("CSV files", "*.csv"), ("All files", "*.*")],\n                title="Test Sonuçlarını Kaydet"\n            )\n            \n            if filename:\n                import csv\n                with open(filename, 'w', newline='', encoding='utf-8') as csvfile:\n                    writer = csv.writer(csvfile)\n                    writer.writerow(['Tarih', 'Test Türü', 'Ping (ms)', 'İndirme (Mbps)', 'Yükleme (Mbps)', 'Sağlayıcı Oranı (%)'])\n                    \n                    for result in self.history_data:\n                        ping = result.get('ping', {}).get('avg', 0)\n                        download = result.get('download_speed', 0)\n                        upload = result.get('upload_speed', 0)\n                        percentage = (download / 1000) * 100 if download > 0 else 0\n                        \n                        writer.writerow([\n                            result.get('timestamp', 'Bilinmiyor'),\n                            result.get('test_type', 'unknown').upper(),\n                            f"{ping:.1f}",\n                            f"{download:.2f}",\n                            f"{upload:.2f}",\n                            f"{percentage:.1f}"\n                        ])\n                \n                messagebox.showinfo("Başarılı", f"Veriler başarıyla dışa aktarıldı: {filename}")\n                \n        except Exception as e:\n            messagebox.showerror("Hata", f"Dışa aktarma hatası: {e}")\n            \n    def run(self):\n        """Uygulamayı çalıştır"""\n        self.root.mainloop()\n\n\ndef main():\n    """Ana fonksiyon"""\n    try:\n        app = SpeedTestGUI()\n        app.run()\n    except Exception as e:\n        messagebox.showerror("Hata", f"Uygulama başlatma hatası: {e}")\n\n\nif __name__ == "__main__":\n    main()