# 🎙️ Whisper Türkçe Çeviri GUI

**Whisper Türkçe Çeviri GUI**, video ve ses dosyalarındaki konuşmaları **otomatik olarak algılayan**,  
metne dönüştüren ve **Türkçeye çeviren** masaüstü tabanlı bir Python uygulamasıdır.

Uygulama tamamen **ücretsiz**, **offline çalışabilir** ve **API anahtarı gerektirmez**.

---

## 🚀 Özellikler

- 🌍 **Otomatik Dil Algılama**
  - Whisper modeli ile kaynak dil otomatik tespit edilir

- 🗣️ **Geniş Dil Desteği**
  - İngilizce
  - İspanyolca
  - Hintçe
  - Urduca (Pakistan)
  - Pencapça
  - Bengalce, Tamilce, Telugu, Malayalam, Sinhala

- 🎬 **Video → Türkçe Altyazı**
  - Videodan konuşmaları çıkarır
  - Türkçeye çevirir
  - Altyazıyı videonun içine **yakılmış (hard-sub)** şekilde ekler

- 🎧 **Ses → Türkçe Metin**
  - MP3, OGG, WAV, M4A desteği
  - Türkçe TXT çıktısı üretir

- 🖥️ **Kullanıcı Dostu GUI**
  - Sekmeli arayüz (Video / Ses)
  - Arka planda işlem (donma yok)

- 🔑 **API Key Gerektirmez**
  - OpenAI API kullanılmaz
  - Tamamen yerel (local) çalışır

---

## 🛠️ Kullanılan Teknolojiler

- **OpenAI Whisper**
- **HuggingFace MarianMT**
- **Tkinter (GUI)**
- **FFmpeg**
- **PyTorch**

---

## 📦 Kurulum

### 1️⃣ Gerekli paketleri yükle
```bash
pip install -r requirements.txt

