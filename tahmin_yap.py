import pandas as pd
import numpy as np
import pickle
import warnings
warnings.filterwarnings('ignore')

def kullanici_input_al():
    """Kullanıcıdan veri girişi alır"""
    print("\n" + "="*80)
    print("BEKLENTİLER KARŞILANDI MI? TAHMİN SİSTEMİ")
    print("="*80)
    print("\nLütfen aşağıdaki bilgileri giriniz:\n")
    
    # Cinsiyet
    while True:
        cinsiyet = input("Cinsiyet (Erkek/Kadın): ").strip()
        if cinsiyet in ['Erkek', 'Kadın']:
            break
        print("Lütfen 'Erkek' veya 'Kadın' giriniz.")
    
    # Yaş
    print("\nYaş grupları:")
    print("1. 18-27")
    print("2. 27-36")
    print("3. 36 dan büyük")
    while True:
        yas_secim = input("Yaş grubunuzu seçin (1/2/3): ").strip()
        if yas_secim == '1':
            yas = '18-27'
            break
        elif yas_secim == '2':
            yas = '27-36'
            break
        elif yas_secim == '3':
            yas = '36 dan büyük'
            break
        print("Lütfen 1, 2 veya 3 giriniz.")
    
    # Üniversite mezunu
    while True:
        universite = input("\nÜniversite mezunu musunuz? (Evet/Hayır): ").strip()
        if universite in ['Evet', 'Hayır']:
            break
        print("Lütfen 'Evet' veya 'Hayır' giriniz.")
    
    # İstenen sektör
    print("\nİstenen sektör seçenekleri:")
    print("1. Farketmez")
    print("2. Mobil")
    print("3. Data bilimci")
    print("4. Siber")
    print("5. Egitim")
    print("6. Oyun")
    
    sektor_map = {
        '1': 'Farketmez',
        '2': 'Mobil',
        '3': 'Data bilimci',
        '4': 'Siber',
        '5': 'Egitim',
        '6': 'Oyun'
    }
    
    while True:
        sektor_secim = input("İstediğiniz sektörü seçin (1-6): ").strip()
        if sektor_secim in sektor_map:
            istenen_sektor = sektor_map[sektor_secim]
            break
        print("Lütfen 1-6 arası bir sayı giriniz.")
    
    # Çalışılan sektör
    print("\nÇalışılan sektör seçenekleri:")
    print("1. Yazılım")
    print("2. Farklı bir sektör")
    print("3. İşsiz")
    
    calisilan_map = {
        '1': 'Yazılım',
        '2': 'Farklı bir sektör',
        '3': 'İşsiz'
    }
    
    while True:
        calisilan_secim = input("Çalıştığınız sektörü seçin (1-3): ").strip()
        if calisilan_secim in calisilan_map:
            calisilan_sektor = calisilan_map[calisilan_secim]
            break
        print("Lütfen 1-3 arası bir sayı giriniz.")
    
    # Beklentiler
    print("\nBeklentiler seçenekleri:")
    print("1. Kendini geliştirme")
    print("2. Ekonomi")
    print("3. Rahat çalıştırma koşulları")
    
    beklenti_map = {
        '1': 'Kendini geliştirme',
        '2': 'Ekonomi',
        '3': 'Rahat çalıştırma koşulları'
    }
    
    while True:
        beklenti_secim = input("Beklentileriniz (1-3): ").strip()
        if beklenti_secim in beklenti_map:
            beklentiler = beklenti_map[beklenti_secim]
            break
        print("Lütfen 1-3 arası bir sayı giriniz.")
    
    # İlk öğrenilen dil
    print("\nİlk öğrendiğiniz yazılım dili:")
    print("1. Python")
    print("2. Java")
    print("3. C")
    print("4. C++")
    print("5. C#")
    print("6. Asp")
    
    dil_map = {
        '1': 'Python',
        '2': 'Java',
        '3': 'C',
        '4': 'C++',
        '5': 'C#',
        '6': 'Asp'
    }
    
    while True:
        dil_secim = input("İlk öğrendiğiniz dil (1-6): ").strip()
        if dil_secim in dil_map:
            ilk_dil = dil_map[dil_secim]
            break
        print("Lütfen 1-6 arası bir sayı giriniz.")
    
    # Veriyi dictionary olarak döndür
    return {
        'Cinsiyet': cinsiyet,
        'Yas': yas,
        'Universite_mezunu': universite,
        'Istenen_sektor': istenen_sektor,
        'Calisilan_sektor': calisilan_sektor,
        'Beklentiler': beklentiler,
        'Ilk_ogrenilen_dil': ilk_dil
    }

def tahmin_yap(kullanici_verisi):
    """Kullanıcı verisini kullanarak tahmin yapar"""
    try:
        # Modeli yükle
        with open('tahmin_modeli.pkl', 'rb') as f:
            model = pickle.load(f)
        
        # Label encoder'ları yükle
        with open('label_encoders.pkl', 'rb') as f:
            label_encoders = pickle.load(f)
        
        with open('target_encoder.pkl', 'rb') as f:
            target_encoder = pickle.load(f)
        
        # Kullanıcı verisini encode et
        feature_columns = ['Cinsiyet', 'Yas', 'Universite_mezunu', 'Istenen_sektor', 
                         'Calisilan_sektor', 'Beklentiler', 'Ilk_ogrenilen_dil']
        
        X_input = []
        for col in feature_columns:
            value = str(kullanici_verisi[col])
            # Eğer değer encoder'da yoksa, en yakın değeri kullan
            try:
                encoded_value = label_encoders[col].transform([value])[0]
            except ValueError:
                # Bilinmeyen değer için en sık kullanılan değeri kullan
                print(f"Uyarı: '{value}' değeri modelde yok, varsayılan değer kullanılıyor.")
                encoded_value = 0
            X_input.append(encoded_value)
        
        # Tahmin yap
        X_input_array = np.array(X_input).reshape(1, -1)
        prediction_encoded = model.predict(X_input_array)[0]
        prediction_proba = model.predict_proba(X_input_array)[0]
        
        # Tahmini decode et
        prediction = target_encoder.inverse_transform([prediction_encoded])[0]
        
        # Olasılıkları al
        evet_olasilik = prediction_proba[1] if len(prediction_proba) > 1 else 0
        hayir_olasilik = prediction_proba[0] if len(prediction_proba) > 0 else 0
        
        return prediction, evet_olasilik, hayir_olasilik
        
    except FileNotFoundError as e:
        print(f"\nHata: Model dosyası bulunamadı: {e}")
        print("Lütfen önce 'python tahmin_modeli.py' komutunu çalıştırın.")
        return None, None, None
    except Exception as e:
        print(f"\nHata: {e}")
        return None, None, None

def main():
    """Ana fonksiyon"""
    # Kullanıcıdan veri al
    kullanici_verisi = kullanici_input_al()
    
    print("\n" + "="*80)
    print("TAHMIN YAPILIYOR...")
    print("="*80)
    
    # Tahmin yap
    prediction, evet_olasilik, hayir_olasilik = tahmin_yap(kullanici_verisi)
    
    if prediction is not None:
        print("\n" + "="*80)
        print("TAHMIN SONUCU")
        print("="*80)
        print(f"\nGirilen Bilgiler:")
        for key, value in kullanici_verisi.items():
            print(f"  {key}: {value}")
        
        print(f"\n{'='*80}")
        print(f"TAHMIN: Beklentileriniz {'KARŞILANMIŞ' if prediction == 'Evet' else 'KARŞILANMAMIŞ'} görünüyor!")
        print(f"{'='*80}")
        print(f"\nOlasılık Dağılımı:")
        print(f"  Evet: %{evet_olasilik*100:.2f}")
        print(f"  Hayır: %{hayir_olasilik*100:.2f}")
        print("\n" + "="*80)
    else:
        print("\nTahmin yapılamadı. Lütfen model dosyalarının mevcut olduğundan emin olun.")

if __name__ == "__main__":
    main()

