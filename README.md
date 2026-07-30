# E-Ticaret Sahtekarlık (Fraud) Tespiti ve Veri Bilimi Projesi

Bu proje, finansal sistemlerin gerçek dünya zorluklarını (gürültü, false positive/negative oranları) simüle etmek amacıyla sentetik e-ticaret verileri üreterek, makine öğrenmesi algoritmaları ile sahtekarlık (fraud) tespiti yapmayı amaçlayan uçtan uca (end-to-end) bir veri bilimi çalışmasıdır.

## Proje Aşamaları ve Metodoloji

1. **Gürültülü Veri Üretimi (Noisy Data Generation):** 
`data_generator.py` dosyası ile 1 milyon satırlık sentetik e-ticaret verisi (JSONL formatında) oluşturulmuştur. Modelin ezber (overfitting) yapmasını engellemek için kurallara "False Positive" (gece pahalı alışveriş yapan masumlar) ve "False Negative" (gündüz ucuz alışveriş yapan kurnaz sahtekarlar) gürültüleri (noise) kasti olarak enjekte edilmiştir.

2. **Keşifçi Veri Analizi (EDA):** 
`data_analysis.py` dosyası ile üretilen veriler incelenmiş, dengesiz veri yapısındaki (imbalanced dataset) uçurumları doğru yorumlayabilmek için Logaritmik Ölçek (Log Scale) ve 24 saatlik zaman çizelgeleri kullanılarak grafikler elde edilmiştir.

3. **Makine Öğrenmesi (Machine Learning):** 
`model_train.py` dosyası kullanılarak Scikit-Learn kütüphanesi üzerinden **Random Forest Classifier** modeli eğitilmiştir. Eğitim işleminin bellek dostu kalması adına verinin ilk 200.000 satırı ile çalışılmıştır.

## Model Başarısı ve Metrikler

Enjekte edilen gürültüler (noise) sonrası model, gerçek dünyaya çok daha yakın ve güvenilir bir başarı oranı yakalamıştır:

* **Genel Doğruluk (Accuracy):** %99.30
* **Sahtekarlık Tespit Duyarlılığı (Fraud Recall):** 0.81 
* **Sahtekarlık Tespit Kesinliği (Fraud Precision):** 0.83

**Analitik Not:** Model, gece vakti yapılan anormal tutarlı işlemlerin büyük çoğunluğunu başarıyla sınıflandırmaktadır. Sisteme kasti olarak eklenen "gece alışveriş yapan masum müşteriler (False Positive)" sebebiyle Precision oranı 0.83 olarak gerçekleşmiştir.

## Kullanılan Teknolojiler
* **Python** (Pandas, Matplotlib, Seaborn)
* **Scikit-Learn** (Random Forest Sınıflandırması)
* **Veri Üretimi:** Faker, JSONL (Streaming formatı)

## Nasıl Çalıştırılır?
Veri seti boyutu (yaklaşık 2.8 GB) nedeniyle depoya eklenmemiştir. Projeyi kendi yerel ortamınızda test etmek için sırasıyla dosyaları çalıştırınız:
1. `python data_generator.py`
2. `python data_analysis.py`
3. `python model_train.py`
