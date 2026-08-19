# 🔥 CELLAD RAT v3.0 - Orrrrospu Professional Edition 🔥

## ⚠️ UYARI AMK!
**Bu araç SADECE eğitim ve pentest amaçlıdır!**
Yasadışı kullanımda anneni sikerler, hapse atarlar, sikini keserler!

---

## 📱 ÖZELLİKLER
- 🎯 **Payload Üretimi** - Meterpreter + Custom APK
- 📡 **Listener** - Reverse TCP/HTTPS
- 📷 **Kamera** - Fotoğraf/Video çek
- 💬 **SMS** - Okuma/Gönderme/Silme
- 📍 **GPS** - Konum takibi
- 📂 **Dosya** - Yükle/İndir/Sil
- 🎙️ **Mikrofon** - Ses kaydı
- 👥 **Rehber** - Çalma
- 📋 **Pano** - Okuma
- 💻 **Shell** - Uzaktan komut
- 🌐 **Web Panel** - Flask arayüz
- 🔐 **AES-256** - Şifreleme

---

## 🛠️ KURULUM
```bash
# Klonla
git clone https://github.com/AdalBey123/CELLAD_RAT.git
cd CELLAD_RAT

# Gereklilikleri yükle
pip install -r requirements.txt

# Termux için:
pkg update && pkg upgrade
pkg install python wget openssl-tool
pip install -r requirements.txt

# Çalıştır
python main.py
