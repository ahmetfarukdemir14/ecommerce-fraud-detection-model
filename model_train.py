import pandas as pd
import json
import os
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import classification_report, accuracy_score

print("Makine Öğrenmesi için veriler yükleniyor...")

# Dosya yolunu güvenli bir şekilde buluyoruz
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
json_file_path = os.path.join(BASE_DIR, "fraud_orders_1m.jsonl")

# 1 Milyon verinin tamamını Python'da tek seferde RAM'e yüklemek bilgisayarı zorlayabilir.
# Bu yüzden model eğitimi için en verimli ve hızlı yöntem olan ilk 200.000 satırı (sample) kullanıyoruz.
max_rows = 200000 

data_list = []
with open(json_file_path, "r", encoding="utf-8") as file:
    for i, line in enumerate(file):
        if i >= max_rows:
            break
        order = json.loads(line)
        
        # Saati ayıklıyoruz
        date_str = order["buyer"]["registration_date"]
        hour = int(date_str.split(" ")[1].split(":")[0])
        
        data_list.append({
            "is_fraud": order["is_fraud"],
            "amount": order["amount"],
            "hour": hour
        })

df = pd.DataFrame(data_list)
print(f"{len(df):,} adet veri başarıyla yüklendi ve modele hazırlanıyor.")

# X -> Girdi Özelliklerimiz (Modelin bakacağı ipuçları: Tutar ve Saat)
X = df[["amount", "hour"]]

# y -> Hedef Değişkenimiz (Modelin bulmaya çalışacağı şey: Sahtekar mı değil mi?)
y = df["is_fraud"]

# Veriyi %80 Eğitim, %20 Test olarak bölüyoruz (stratify=y ile sahtekarlık oranını her iki gruba da eşit dağıtıyoruz)
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42, stratify=y)

print("Yapay Zeka (Random Forest Classifier) modeli eğitiliyor... Lütfen bekleyin.")

# Random Forest modelimizi kuruyoruz
model = RandomForestClassifier(n_estimators=50, random_state=42)

# Modeli eğitiyoruz (Öğrenme aşaması)
model.fit(X_train, y_train)

print("Model eğitimi tamamlandı! Görünmeyen test verileriyle test ediliyor...\n")

# Model daha önce hiç görmediği test verileri üzerinden tahmin yapıyor
y_pred = model.predict(X_test)

# --- MODEL BAŞARI RAPORU ---
print("=" * 40)
print("       MAKİNE ÖĞRENMESİ BAŞARI RAPORU       ")
print("=" * 40)
print(f"Genel Doğruluk (Accuracy): {accuracy_score(y_test, y_pred) * 100:.2f}%\n")

print("Detaylı Sınıflandırma Raporu (Classification Report):")
print(classification_report(y_test, y_pred, target_names=["Normal (0)", "Fraud (1)"]))
print("=" * 40)
print("Tebrikler! Yapay zeka modelin başarıyla eğitildi ve dolandırıcıları tespit etti.")