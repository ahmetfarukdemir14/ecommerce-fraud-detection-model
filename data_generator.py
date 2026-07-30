import json
import random
from faker import Faker

fake = Faker('tr_TR')

def generate_logical_order():
    is_fraud = random.random() < 0.02

    # --- KURAL SETİ (GÜRÜLTÜ - NOISE EKLENMİŞ HALİ) ---
    if is_fraud:
        # SAHTEKAR MANTIĞI
        if random.random() < 0.10: 
            # %10 İhtimalle Zeki Sahtekar (Gündüz vakti ufak işlem yaparak modelden kaçmaya çalışır)
            price = round(random.uniform(20.0, 750.0), 2)
            quantity = random.randint(1, 3)
            hour = str(random.randint(8, 23)).zfill(2)
        else:
            # %90 İhtimalle Klasik Sahtekar (Gece yarısı, yüksek tutar)
            price = round(random.uniform(5000.0, 30000.0), 2)
            quantity = random.randint(5, 10)
            hour = str(random.randint(1, 5)).zfill(2)
    else:
        # NORMAL İNSAN MANTIĞI
        if random.random() < 0.03:
            # %3 İhtimalle Uykusu Kaçan Masum Müşteri (FALSE POSITIVE GÜRÜLTÜSÜ)
            # Gece 01-05 arası pahalı bir şey alıyor ama sahtekar değil.
            price = round(random.uniform(5000.0, 30000.0), 2)
            quantity = random.randint(1, 2)
            hour = str(random.randint(1, 5)).zfill(2)
        else:
            # %97 İhtimalle Klasik Masum Müşteri
            if random.random() < 0.85:
                price = round(random.uniform(20.0, 750.0), 2)
            else:
                price = round(random.uniform(750.0, 3000.0), 2)
            quantity = random.randint(1, 3)
            hour = str(random.randint(8, 23)).zfill(2)

    total_amount = round(price * quantity, 2)
    tax_amount = round(total_amount * 0.20, 2)
    
    raw_date = fake.date_this_year().strftime("%Y-%m-%d")
    minute = str(random.randint(0, 59)).zfill(2)
    second = str(random.randint(0, 59)).zfill(2)
    transaction_date = f"{raw_date} {hour}:{minute}:{second}"

    first_name = fake.first_name()
    last_name = fake.last_name()
    email = fake.email()
    phone = f"+905{random.randint(10000000, 99999999)}"
    address = fake.address().replace("\n", " ")
    
    order = {
      "is_fraud": 1 if is_fraud else 0,
      "amount": total_amount,
      "basket_items": [
        {
          "category1": random.choice(["Electronics", "Clothing", "Home", "Collectibles"]),
          "category2": random.choice(["Accessories", "Gadgets", "Shoes", "Decor"]),
          "commission_amount": round(total_amount * 0.05, 2),
          "coupon": random.choice(["", "DISCOUNT10", "WELCOME20"]),
          "coupon_discount": random.choice([0, 0.1, 0.2]),
          "data": fake.sentence(nb_words=3),
          "id": f"BI{random.randint(100, 999)}",
          "item_type": "PHYSICAL",
          "mcc": str(random.randint(1000, 9999)),
          "name": fake.word().capitalize(),
          "paid_amount": total_amount,
          "payer": {
            "address": address,
            "email": email,
            "identity_number": str(random.randint(10000000000, 99999999999)),
            "name": first_name,
            "phone": phone,
            "reference_id": fake.uuid4().replace("-", "")[:8],
            "surname": last_name,
            "tax_office": fake.city(),
            "title": fake.company(),
            "type": "PERSONAL",
            "vat": str(fake.random_number(digits=10))
          },
          "price": price,
          "quantity": quantity,
          "quantity_float": float(quantity),
          "quantity_unit": "unit",
          "sub_merchant_key": fake.uuid4(),
          "sub_merchant_price": str(round(price * 0.9, 2))
        }
      ],
      "billing_address": {
        "address": address,
        "billing_type": "PERSONAL",
        "citizenship": "TR",
        "city": fake.city(),
        "contact_name": f"{first_name} {last_name}",
        "contact_phone": phone,
        "country": "TR",
        "district": fake.city_suffix(),
        "neighbourhood": fake.street_name(),
        "street1": fake.street_address(),
        "street2": "",
        "street3": "",
        "tax_office": fake.city(),
        "title": fake.company(),
        "vat_number": str(fake.random_number(digits=10)),
        "zip_code": fake.postcode()
      },
      "buyer": {
        "birth_date": fake.date_of_birth(minimum_age=18, maximum_age=70).strftime("%Y-%m-%d"),
        "city": fake.city(),
        "country": "Turkey",
        "education": "01",
        "email": email,
        "gsm_number": phone,
        "id": f"BY{random.randint(100,999)}",
        "identity_number": str(random.randint(10000000000, 99999999999)),
        "income_type": "01",
        "ip": fake.ipv4(),
        "last_login_date": fake.date_time_this_year().strftime("%Y-%m-%d %H:%M:%S"),
        "name": first_name,
        "occupation": "01",
        "registration_address": address,
        "registration_date": transaction_date,
        "surname": last_name,
        "title": random.choice(["Mr.", "Mrs.", "Ms."]),
        "zip_code": fake.postcode()
      },
      "checkout_design": {
        "input_background_color": "#ffffff",
        "input_text_color": "#000000",
        "label_text_color": "#000000",
        "left_background_color": "#ffffff",
        "logo": "https://www.example.com/logo.png",
        "order_detail_html": "<html>order detail html</html>",
        "pay_button_color": "#00a0e0",
        "redirect_url": "https://www.example.com/redirect",
        "right_background_color": "#ffffff",
        "text_color": "#000000"
      },
      "consents": [{"title": "I agree to the terms and conditions.", "url": "https://www.example.com/terms"}],
      "conversation_id": fake.uuid4(),
      "currency": "TRY",
      "enabled_installments": [1, 2, 3, 6],
      "external_reference_id": fake.uuid4(),
      "locale": "tr",
      "metadata": [{"key": "campaign", "value": "summer_sale"}],
      "order_cards": [{"card_id": fake.uuid4().replace("-", "")[:8], "card_sequence": 1}],
      "paid_amount": total_amount,
      "partial_payment": True,
      "payment_failure_url": "https://www.example.com/fail",
      "payment_methods": True,
      "payment_mode": "auth",
      "payment_options": ["credit_card", "bank_transfer"],
      "payment_success_url": "https://www.example.com/success",
      "tax_amount": tax_amount,
      "three_d_force": random.choice([True, False])
    }
    
    return order

print("Gürültülü (Noisy) akıllı veri üretimi başlıyor...")

target_rows = 1000000

with open("fraud_orders_1m.jsonl", "w", encoding="utf-8") as file:
    for i in range(target_rows):
        new_order = generate_logical_order()
        file.write(json.dumps(new_order, ensure_ascii=False) + "\n")
        
        if (i + 1) % 100000 == 0:
            print(f"{i + 1} adet sipariş üretildi...")

print("İşlem Tamamlandı! İçerisinde False Positive gürültüsü bulunan veri setimiz hazır.")