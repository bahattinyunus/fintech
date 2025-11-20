<div align="center">

# 🏦 Fintech Backend Starter

Minimal ama gerçekçi bir **FastAPI tabanlı fintech backend iskeleti**. Hesap/bakiye mantığı, modüler klasör yapısı ve testlerle birlikte gelir.

![Python](https://img.shields.io/badge/Python-3.11%2B-blue)
![FastAPI](https://img.shields.io/badge/FastAPI-0.115.x-green)
![License](https://img.shields.io/badge/license-MIT-yellow)

</div>

---

## 🚀 Özellikler

- **FastAPI** ile HTTP API
- `internal/core/accounts` altında basit **Account** domain modeli
- `pkg/money` ile **Decimal tabanlı para hesaplama** (kuruş/cent cinsinden)
- Sağlık kontrol endpoint’i: `GET /health`
- Demo hesap için bakiye endpoint’i: `GET /accounts/demo-1/balance`
- `pytest` ile temel test altyapısı

---

## 🧱 Klasör Yapısı

```text
fintek/
├── cmd/
│   └── api_server/
│       └── main.py          # FastAPI entrypoint
├── internal/
│   └── core/
│       └── accounts/
│           ├── models.py    # Account domain modeli
│           └── service.py   # In-memory account servisi
├── pkg/
│   ├── money/               # Para birimi helper'ları
│   └── logger/              # Logger helper (şimdilik opsiyonel)
├── tests/
│   └── test_health.py       # /health endpoint testi
├── requirements.txt
├── LICENSE
└── README.md
```

---

## 🛠 Teknolojiler

- **Python** 3.11+
- **FastAPI** + **Uvicorn**
- **Pydantic**
- **Pytest**

---

## ⚙️ Kurulum

Projeyi klonladıktan sonra kök dizinde:

```bash
pip install -r requirements.txt
```

İsteğe bağlı olarak bir virtualenv/conda env kullanabilirsin.

---

## ▶️ Çalıştırma

Kök dizinde:

```bash
uvicorn cmd.api_server.main:app --reload
```

Sonra:

- Sağlık kontrolü: <http://127.0.0.1:8000/health>
- Demo hesap bakiyesi: <http://127.0.0.1:8000/accounts/demo-1/balance>

Swagger UI için: <http://127.0.0.1:8000/docs>

---

## ✅ Testler

```bash
pytest
```

---

## � API Kullanımı

### Sağlık Kontrolü

```bash
curl http://127.0.0.1:8000/health
```

Örnek cevap:

```json
{"status": "ok"}
```

### Demo Hesap Bakiyesi

```bash
curl http://127.0.0.1:8000/accounts/demo-1/balance
```

Örnek cevap:

```json
{
  "account_id": "demo-1",
  "owner_name": "Demo Kullanıcı",
  "balance": "100.00",
  "currency": "TRY"
}
```

---

## 🗺 Roadmap / TODO

- **Ledger (Defter) Modülü**: `internal/core/ledger` altında çift taraflı kayıt yapısı
- **Transfer İşlemleri**: `/transactions` endpoint’leri ve idempotent ödeme akışı
- **Gateway Katmanı**: `internal/gateways` ile sahte bir ödeme sağlayıcı entegrasyonu
- **Gelişmiş Testler**: race condition ve idempotency testleri

---

## �📄 Lisans

Bu proje **MIT Lisansı** ile lisanslanmıştır. Detaylar için `LICENSE` dosyasına bak.

---

## 📚 Ek Notlar ve Fintech Arka Planı

Aşağıdaki kısım, fintech konseptini ve alanlarını daha detaylı anlatan notlardan oluşur.

## 💡 Yapay Zeka ve Fintech

* **Fraud Detection:** Anormal finansal işlemlerin tespiti
* **Risk Analysis:** Kredi ve yatırım risklerinin tahmini
* **Chatbot ve Müşteri Hizmetleri:** NLP ile müşteri destek otomasyonu
* **Deep Fake Finansal Güvenlik:** Sesli kimlik doğrulamada derin öğrenme

---

## 📚 Öğrenme Kaynakları

* [Finextra](https://www.finextra.com/)
* [The Financial Technology Report](https://thefinancialtechnologyreport.com/)
* [Investopedia - Fintech](https://www.investopedia.com/terms/f/fintech.asp)
* [Coursera - Fintech Specialization](https://www.coursera.org/specializations/wharton-fintech)

---

## ⚡ Özet

Fintech, finans ve teknolojiyi birleştirerek daha hızlı, güvenli ve erişilebilir finansal hizmetler sunar. Gelecekte ödeme sistemleri, dijital bankacılık, yatırım yönetimi ve sigortacılıkta devrim yaratmaya devam edecektir.

Tamam, fintech konusunu detaylı, derinlemesine ve akıcı bir şekilde anlatayım. Hazır ol, biraz uzun olacak ama kafanda her şeyi netleştirecek.

---

## **Fintech Nedir?**

“Fintech” (Financial Technology), finansal hizmetlerin teknolojiyle buluştuğu alanı ifade eder. Yani banka işlemleri, ödeme sistemleri, yatırım, kredi ve sigorta gibi klasik finans hizmetlerini daha hızlı, daha güvenli ve daha kullanıcı dostu hâle getiren teknolojik çözümler bütünüdür.

Fintech, bir bakıma finansal sistemin “dijitalleşmiş hâli”dir. Ama sadece dijital bankacılık demek değil; aynı zamanda yapay zeka, veri analitiği, blockchain, mobil uygulamalar ve hatta oyunlaştırılmış finansal deneyimleri de kapsar.

---

## **Fintech’in Tarihçesi ve Evrimi**

1. **1970-1990:** İlk dijital bankacılık denemeleri, ATM’ler ve bankacılık yazılımları.
2. **1990-2000:** İnternet bankacılığı yaygınlaştı; kredi kartı işlemleri online hâle geldi.
3. **2000-2010:** PayPal, MoneyGram gibi dijital ödeme sistemleri ortaya çıktı.
4. **2010-2020:** Mobil bankacılık, neobank’ler ve P2P lending platformları yükseldi. Blockchain ve kripto paralar popüler oldu.
5. **2020 sonrası:** AI tabanlı yatırım, otomatik finansal danışmanlar (robo-advisor), insurtech ve dijital cüzdanlar finans dünyasını şekillendiriyor.

---

## **Fintech’in Ana Alanları**

### 1. **Dijital Ödeme Sistemleri**

* Mobil cüzdanlar: Apple Pay, Google Pay, Samsung Pay
* QR kod ile ödeme ve temassız ödemeler
* Online ödeme entegrasyonları: Stripe, PayPal, BKM Express

**Avantaj:** Hızlı, güvenli ve düşük maliyetli işlemler.

---

### 2. **Dijital Bankacılık ve Neobank’ler**

* Fiziksel şube gerektirmeyen bankacılık
* Hızlı hesap açma, düşük ücretler, kullanıcı dostu arayüzler
* Örnekler: N26, Revolut, Monzo

**Avantaj:** Şube masraflarını azaltır, tüm işlemler mobil ve online yapılabilir.

---

### 3. **Kredi ve Ödünç Alma Platformları**

* Peer-to-peer lending (kişiden kişiye kredi)
* Risk analizi ve kredi skoru algoritmaları
* Online kredi başvurusu ve anlık onay

**Avantaj:** Bankalara bağlı kalmadan hızlı ve esnek kredi seçenekleri.

---

### 4. **Yatırım ve Robo-Advisor**

* Algoritmik portföy yönetimi
* Otomatik alım-satım ve yatırım önerileri
* AI ile kişiselleştirilmiş yatırım stratejileri

**Avantaj:** Profesyonel danışmanlık maliyetini düşürür, yatırımcılara zaman kazandırır.

---

### 5. **Sigorta Teknolojileri (InsurTech)**

* Poliçe yönetimi otomasyonu
* AI ile risk ve hasar tahmini
* Mikro sigortacılık ve hızlı ödeme sistemleri

**Avantaj:** Daha şeffaf, hızlı ve kullanıcı dostu sigorta deneyimi.

---

### 6. **Blockchain ve Kripto Finans**

* Dijital varlık yönetimi (Bitcoin, Ethereum)
* Akıllı sözleşmeler ve DeFi (Decentralized Finance)
* Merkeziyetsiz ödeme ve borç platformları

**Avantaj:** Merkezi otoritelerden bağımsız, güvenli ve şeffaf finansal işlemler.

---

## **Fintech’in Teknolojileri**

1. **Backend ve API’ler:** Python, Java, Node.js
2. **Frontend:** React, Angular, Vue.js
3. **Veri Analitiği ve Yapay Zeka:** Pandas, TensorFlow, PyTorch
4. **Blockchain:** Solidity, Ethereum, Hyperledger
5. **Ödeme Sistemleri:** Stripe API, PayPal API, BKM Express
6. **Siber Güvenlik:** Şifreleme, fraud detection, iki faktörlü doğrulama

---

## **Fintech’in Avantajları**

* Hız: Finansal işlemler saniyeler içinde yapılabilir.
* Erişilebilirlik: Banka şubesi olmasa bile finans hizmetine erişim.
* Kişiselleştirme: Yapay zeka ile kullanıcıya özel çözümler.
* Düşük Maliyet: Fiziksel şube ve insan maliyeti düşer.
* Güvenlik: Blockchain ve şifreleme teknolojileriyle yüksek güvenlik.

---

## **Fintech’in Zorlukları**

* Regülasyon: Finans sektörü sıkı denetlenir, uyum zorunludur.
* Siber Güvenlik: Kötü niyetli saldırılar ciddi risk oluşturur.
* Teknoloji Bağımlılığı: Sistem arızaları büyük sorun yaratabilir.
* Kullanıcı Güveni: Yeni finansal uygulamalara güven kazanmak zaman alır.

---

## **Gelecek Trendleri**

* AI tabanlı kredi ve yatırım değerlendirmeleri
* Dijital kimlik doğrulama ve biyometrik güvenlik
* NFT ve dijital varlık tabanlı finansal ürünler
* Mikro ve sosyal finans: Küçük yatırımlar ve sosyal etkileşimle finans

---

Özetle, fintech sadece bir teknoloji değil; finansın yeniden tasarlanmasıdır. Artık bankalar, ödeme sağlayıcıları ve yatırım platformları kullanıcı odaklı, hızlı, güvenli ve veri tabanlı çözümler sunmak zorunda.
