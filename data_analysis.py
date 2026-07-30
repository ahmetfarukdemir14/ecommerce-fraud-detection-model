import pandas as pd
import json
import matplotlib.pyplot as plt
import seaborn as sns
import os

print("1 Milyon satırlık veri okunuyor. Sadece gerekli sütunlar ayıklanıyor...")
print("Bu işlem bilgisayarının hızına göre 1-2 dakika sürebilir.")

# DOSYA YOLU ÇÖZÜMÜ: Kodun çalıştığı tam dizini otomatik olarak buluyoruz
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
json_file_path = os.path.join(BASE_DIR, "fraud_orders_1m.jsonl")

# 1. BÜYÜK VERİYİ OPTİMİZE OKUMA
data_list = []
with open(json_file_path, "r", encoding="utf-8") as file:
    for line in file:
        order = json.loads(line)
        
        # Saati parçalayarak alıyoruz
        date_str = order["buyer"]["registration_date"]
        hour = int(date_str.split(" ")[1].split(":")[0])
        
        data_list.append({
            "is_fraud": order["is_fraud"],
            "amount": order["amount"],
            "hour": hour
        })

# Listeyi Pandas DataFrame'ine çeviriyoruz
df = pd.DataFrame(data_list)
print("Veri başarıyla DataFrame'e dönüştürüldü! Grafikler oluşturuluyor...")

# Grafik stillerini ayarlayalım
sns.set_theme(style="whitegrid")

# --- GRAFİK 1: Normal vs Fraud Dağılımı ---
plt.figure(figsize=(8, 5))
ax = sns.countplot(data=df, x="is_fraud", palette="Set2")
plt.title("Normal (0) vs Sahtekar (1) İşlem Sayısı")
plt.xlabel("İşlem Tipi")
plt.ylabel("Sipariş Sayısı")

# Sütunların üzerine sayıları yazdıralım
for p in ax.patches:
    ax.annotate(f'{int(p.get_height()):,}', (p.get_x() + 0.3, p.get_height() + 5000))

grafik1_path = os.path.join(BASE_DIR, "grafik1_dagilim.png")
plt.savefig(grafik1_path, dpi=300, bbox_inches='tight')
plt.close()

# --- GRAFİK 2: İşlem Tutarı Kıyaslaması (Logaritmik Ölçek İle Düzeltildi) ---
plt.figure(figsize=(10, 6))
sns.boxplot(data=df, x="is_fraud", y="amount", palette="Set1")
plt.title("Normal ve Sahtekar İşlemlerin Tutar Dağılımı (Logaritmik Ölçek)")
plt.xlabel("İşlem Tipi (0: Normal, 1: Fraud)")
plt.ylabel("Sepet Tutarı (TL) - Log Skalası")
plt.yscale("log") # Ezilmeyi önleyen kritik kod satırı

grafik2_path = os.path.join(BASE_DIR, "grafik2_tutar_kiyaslamasi.png")
plt.savefig(grafik2_path, dpi=300, bbox_inches='tight')
plt.close()

# --- GRAFİK 3: Saatlere Göre Sahtekarlık Analizi (24 Saat Ekseni Düzeltildi) ---
plt.figure(figsize=(12, 6))

# Sadece sahtekar işlemleri alıp, 0'dan 23'e kadar tüm saatleri eksene zorluyoruz
fraud_series = df[df["is_fraud"] == 1].groupby("hour").size()
fraud_series = fraud_series.reindex(range(24), fill_value=0) # Olmayan saatlere 0 basıyoruz
fraud_by_hour = fraud_series.reset_index(name="count")
fraud_by_hour.columns = ["hour", "count"]

sns.barplot(data=fraud_by_hour, x="hour", y="count", color="crimson")
plt.title("Günün Saatlerine Göre Sahtekar (Fraud) İşlem Yoğunluğu")
plt.xlabel("Saat (0-23)")
plt.ylabel("Sahtekar İşlem Sayısı")

grafik3_path = os.path.join(BASE_DIR, "grafik3_saat_analizi.png")
plt.savefig(grafik3_path, dpi=300, bbox_inches='tight')
plt.close()

print(f"Analiz tamamlandı! 3 adet HATA SIZ grafik şu klasöre kaydedildi: {BASE_DIR}")