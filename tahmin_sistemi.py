"""
Beklentiler Karşılandı mı? Tahmin Sistemi
Bu script, modeli eğitir ve kullanıcıdan input alarak tahmin yapar.
"""

import os
import sys

def main():
    print("="*80)
    print("BEKLENTİLER KARŞILANDI MI? TAHMİN SİSTEMİ")
    print("="*80)
    
    # Önce veri dosyasının var olup olmadığını kontrol et
    if not os.path.exists('yazilimci_anket_verisi.csv'):
        print("\n⚠ UYARI: yazilimci_anket_verisi.csv dosyası bulunamadı!")
        print("Önce veri_analizi.py scriptini çalıştırmanız gerekiyor.")
        cevap = input("\nŞimdi veri_analizi.py'yi çalıştırmak ister misiniz? (e/h): ").strip().lower()
        if cevap == 'e':
            print("\nVeri analizi scripti çalıştırılıyor...")
            import subprocess
            subprocess.run([sys.executable, 'veri_analizi.py'])
        else:
            print("Lütfen önce veri_analizi.py scriptini çalıştırın.")
            return
    
    # Model dosyasının var olup olmadığını kontrol et
    if not os.path.exists('tahmin_modeli.pkl'):
        print("\n⚠ Model dosyası bulunamadı. Model eğitiliyor...")
        import subprocess
        result = subprocess.run([sys.executable, 'tahmin_modeli.py'], capture_output=True, text=True)
        print(result.stdout)
        if result.returncode != 0:
            print("Hata:", result.stderr)
            return
    
    # Tahmin yap
    print("\n" + "="*80)
    print("TAHMIN SİSTEMİNE HOŞ GELDİNİZ!")
    print("="*80)
    
    from tahmin_yap import main as tahmin_main
    tahmin_main()
    
    # Tekrar tahmin yapmak isteyip istemediğini sor
    while True:
        tekrar = input("\nBaşka bir tahmin yapmak ister misiniz? (e/h): ").strip().lower()
        if tekrar == 'e':
            tahmin_main()
        else:
            print("\nTeşekkürler! İyi günler!")
            break

if __name__ == "__main__":
    main()





