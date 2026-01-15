import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.preprocessing import LabelEncoder
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix
import pickle
import warnings
warnings.filterwarnings('ignore')

# Veriyi yükle
print("="*80)
print("VERİ YÜKLENİYOR VE MODEL EĞİTİLİYOR...")
print("="*80)

try:
    df = pd.read_csv('yazilimci_anket_verisi.csv', encoding='utf-8-sig')
    df = df.dropna(how='all')
    print(f"✓ {len(df)} kayıt yüklendi!")
except FileNotFoundError:
    print("Hata: yazilimci_anket_verisi.csv dosyası bulunamadı!")
    print("Lütfen önce veri_analizi.py scriptini çalıştırın.")
    exit(1)

# Gerekli sütunları kontrol et
required_columns = ['Cinsiyet', 'Yas', 'Universite_mezunu', 'Istenen_sektor', 
                   'Calisilan_sektor', 'Beklentiler', 'Beklentiler_karsilandi', 
                   'Ilk_ogrenilen_dil']

missing_columns = [col for col in required_columns if col not in df.columns]
if missing_columns:
    print(f"Hata: Eksik sütunlar: {missing_columns}")
    print(f"Mevcut sütunlar: {list(df.columns)}")
    exit(1)

# Veriyi temizle - hedef değişkeni olmayan satırları sil
df = df.dropna(subset=['Beklentiler_karsilandi'])
df = df[df['Beklentiler_karsilandi'].isin(['Evet', 'Hayır'])]

# Özellik seçimi (hedef değişken hariç)
feature_columns = ['Cinsiyet', 'Yas', 'Universite_mezunu', 'Istenen_sektor', 
                  'Calisilan_sektor', 'Beklentiler', 'Ilk_ogrenilen_dil']

# Eksik değerleri temizle
df = df.dropna(subset=feature_columns)

print(f"✓ {len(df)} geçerli kayıt ile model eğitilecek")

# Kategorik değişkenleri sayısal değerlere dönüştür
label_encoders = {}
X_encoded = pd.DataFrame()

for col in feature_columns:
    le = LabelEncoder()
    X_encoded[col] = le.fit_transform(df[col].astype(str))
    label_encoders[col] = le

# Hedef değişkeni encode et
target_encoder = LabelEncoder()
y = target_encoder.fit_transform(df['Beklentiler_karsilandi'])

# Veriyi eğitim ve test setlerine ayır
X_train, X_test, y_train, y_test = train_test_split(
    X_encoded, y, test_size=0.2, random_state=42, stratify=y
)

# Model eğitimi
print("\nModel eğitiliyor...")
model = RandomForestClassifier(n_estimators=100, random_state=42, max_depth=10)
model.fit(X_train, y_train)

# Model performansını değerlendir
y_pred = model.predict(X_test)
accuracy = accuracy_score(y_test, y_pred)

print(f"\n✓ Model eğitildi!")
print(f"✓ Test doğruluğu: {accuracy*100:.2f}%")

# Modeli kaydet
with open('tahmin_modeli.pkl', 'wb') as f:
    pickle.dump(model, f)

# Label encoder'ları kaydet
with open('label_encoders.pkl', 'wb') as f:
    pickle.dump(label_encoders, f)

with open('target_encoder.pkl', 'wb') as f:
    pickle.dump(target_encoder, f)

print(f"✓ Model kaydedildi: tahmin_modeli.pkl")
print(f"✓ Label encoder'lar kaydedildi")

# Özellik önemleri
feature_importance = pd.DataFrame({
    'Özellik': feature_columns,
    'Önem': model.feature_importances_
}).sort_values('Önem', ascending=False)

print("\n" + "="*80)
print("ÖZELLİK ÖNEMLERİ")
print("="*80)
print(feature_importance.to_string(index=False))

print("\n" + "="*80)
print("MODEL HAZIR! Kullanıcı input'u alınabilir.")
print("="*80)

