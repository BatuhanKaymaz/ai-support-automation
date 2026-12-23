# AI Support Automation

Gelen müşteri e-postalarını okuyan, MySQL'deki ürün ve fiyat listesine bakan ve **Google Gemini** ile Türkçe, nazik bir yanıt metni üreten FastAPI servisi. Zapier (Gmail webhook) ile e-posta akışına bağlanacak şekilde tasarlandı.

```
Gmail ─► Zapier ─► POST /ask ─► FastAPI ─► MySQL (ürün/fiyat) ─► Gemini ─► yanıt metni ─► Zapier ─► Gmail
```

## Projenin amacı

- **Tekrarlayan soruları otomatikleştirmek:** Müşteriler e-postayla çoğunlukla "bu ürün var mı, fiyatı ne?" diye sorar; bu yanıtların elle yazılması zaman alır.
- **Doğru bilgiyle cevap:** Yanıt yapay zekânın tahminine değil, veritabanındaki güncel ürün ve fiyat listesine dayanır; ürün yoksa en yakın benzeri önerilir.
- **Kod yazmadan e-posta entegrasyonu:** Gmail ve Zapier ile bağlanarak mevcut e-posta akışına dokunmadan çalışır.
- **Öğrenme ve prototip:** LLM, veritabanı ve otomasyon araçlarını uçtan uca birleştiren çalışan bir örnek (proof of concept) olarak geliştirilmiştir.

## Teknoloji

Python · FastAPI · MySQL (`mysql-connector-python`) · Google Gemini (`gemini-2.5-flash`, `google-genai`) · Zapier · Ngrok (yerel geliştirmede tünel)

## Uç nokta

`POST /ask`

```json
{
  "customer_email": "musteri@ornek.com",
  "email_content": "X ürününün fiyatı nedir?"
}
```

Yanıt, Zapier'in Gmail adımına verilecek alanları içerir: `to`, `subject`, `body`.

## Yapı

| Yol | Görev |
|---|---|
| `app/main.py` | FastAPI uygulaması |
| `app/routers/router.py` | `/ask` uç noktası |
| `app/schemas/email_schema.py` | İstek şeması (Pydantic) |
| `app/services/ai_email_service.py` | Gelen e-postayı karşılar, yanıt paketini hazırlar |
| `app/services/ai_services.py` | Ürün listesini çeker, Gemini'ye istem gönderir |
| `app/database/database.py` | MySQL bağlantısı ve sorgu yardımcısı |

## Kurulum

```sh
git clone https://github.com/BatuhanKaymaz/ai-support-automation.git
cd ai-support-automation
pip install -r app/requirements.txt
```

Proje kökünde `.env` dosyası oluşturun (git'e girmez):

```
DB_HOST=localhost
DB_USER=...
DB_PASSWORD=...
DB_NAME=products
GEMINI_API_KEY=...
```

Servis, `products.database1` tablosunda `name` ve `price` sütunlarını bekler.

```sh
uvicorn app.main:app --reload
```

Zapier'in erişmesi için yerel sunucuyu `ngrok http 8000` ile dışarı açın ve webhook adresini Zapier'e girin.

## Bilinen sınırlar

Bu, v1.0.0 olarak yayımlanmış bir **prototiptir**: sağlık/kimlik doğrulama uç noktası ve otomatik test yoktur, ürün eşleştirmesini Gemini istemi yapar. Üretim için `/ask` uç noktasına yetkilendirme, hata günlüğü ve testler eklenmelidir.

## Claude ile geliştirme

Servisin yapısı ve sonraki iyileştirmeler [Claude Code](https://claude.com/claude-code) ile yürütülmektedir.
