#!/usr/bin/env python3
"""
Hızlı İnternet Hızı Testi - Ana Başlatıcı
Konsol veya GUI uygulamasını seçerek başlatır
"""

import sys
import os
import subprocess


def main():
    """Ana menü ve uygulama başlatıcı"""
    print("\n" + "="*60)
    print("          🚀 HIZLI İNTERNET HIZI TESTİ 🚀")
    print("="*60)
    print("1000 Mbps sağlayıcı iddiasını test edelim!")
    print("="*60 + "\n")
    
    print("Hangi uygulamayı çalıştırmak istiyorsunuz?\n")
    print("1. 💻 Konsol Uygulaması (Metin tabanlı)")
    print("2. 🖼️  GUI Uygulaması (Grafik arayüzlü)")
    print("3. ❌ Çıkış")
    
    while True:
        choice = input("\nSeçiminiz (1-3): ").strip()
        
        if choice == '1':
            print("\n🚀 Konsol uygulaması başlatılıyor...")
            try:
                console_script = os.path.join(os.path.dirname(__file__), 'speedtest_console.py')
                subprocess.run([sys.executable, console_script])
            except Exception as e:
                print(f"❌ Konsol uygulaması başlatılamadı: {e}")
                print("Manuel olarak çalıştırmayı deneyin: python speedtest_console.py")
            break
            
        elif choice == '2':
            print("\n🖼️  GUI uygulaması başlatılıyor...")
            try:
                gui_script = os.path.join(os.path.dirname(__file__), 'gui', 'speedtest_simple_gui.py')
                subprocess.run([sys.executable, gui_script])
            except Exception as e:
                print(f"❌ GUI uygulaması başlatılamadı: {e}")
                print("Manuel olarak çalıştırmayı deneyin: python gui/speedtest_simple_gui.py")
                print("Tkinter yüklü değilse konsol uygulamasını kullanın.")
            break
            
        elif choice == '3':
            print("\n👋 Güle güle! İyi hızlar dileriz!")
            break
            
        else:
            print("❌ Geçersiz seçim! Lütfen 1-3 arası bir sayı girin.")


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n👋 Uygulama iptal edildi. İyi günler!")
    except Exception as e:
        print(f"\n❌ Beklenmeyen hata: {e}")
        print("Lütfen README.md dosyasını okuyun veya manuel olarak uygulamaları başlatın.")