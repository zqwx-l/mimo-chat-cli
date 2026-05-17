🌐 [English](README.md)

# 🤖 MiMo Chat CLI

<div align="center">

[![Python](https://img.shields.io/badge/Python-3.8%2B-blue?style=for-the-badge&logo=python&logoColor=white)](https://python.org)
[![License](https://img.shields.io/badge/License-MIT-green?style=for-the-badge)](LICENSE)
[![MiMo](https://img.shields.io/badge/Powered%20by-Xiaomi%20MiMo-orange?style=for-the-badge)](https://api.xiaomimimo.com)
[![Creator Program](https://img.shields.io/badge/Xiaomi%20MiMo-Orbit%20100T%20Creator-red?style=for-the-badge)](https://xiaomimimo.com)

**Terminal chatbot bertenaga Xiaomi MiMo AI — streaming, berwarna, dan intuitif.**

*Dibuat untuk **Xiaomi MiMo Orbit 100T Creator Program** 🚀*

</div>

---

## ✨ Fitur

- 🌊 **Streaming Response** — Streaming token secara real-time untuk pengalaman chat yang natural
- 🎨 **Syntax Highlighting** — Pewarnaan kode yang indah di terminal
- 💬 **Conversation History** — Menjaga konteks sepanjang sesi
- 🌈 **Warna Terminal** — Output berwarna menggunakan library Rich
- ⚡ **Slash Commands** — Aksi cepat dengan perintah yang intuitif
- 💾 **Save Chat** — Ekspor percakapan untuk referensi nanti
- ⚙️ **Konfigurasi Mudah** — Setup sederhana dengan file `.env`
- 📦 **Portable** — Ringan dan mudah dijalankan di mana saja

---

## 🎮 Slash Commands

| Perintah | Deskripsi |
|----------|-----------|
| `/help` | Tampilkan perintah yang tersedia |
| `/clear` | Hapus riwayat percakapan |
| `/exit` | Keluar dari aplikasi |
| `/quit` | Keluar dari aplikasi |
| `/save` | Simpan percakapan ke file |
| `/history` | Tampilkan riwayat percakapan |
| `/model` | Ganti atau tampilkan model saat ini |
| `/system` | Atur system prompt |

---

## 🚀 Instalasi

```bash
# Clone repositori
git clone https://github.com/zqwx-l/mimo-chat-cli.git
cd mimo-chat-cli

# Buat virtual environment
python -m venv venv
source venv/bin/activate  # Linux/Mac
# venv\Scripts\activate   # Windows

# Install dependensi
pip install -r requirements.txt

# Konfigurasi environment
cp .env.example .env
# Edit .env dan tambahkan API key MiMo kamu
```

---

## 💻 Penggunaan

```bash
# Jalankan dengan pengaturan default
python main.py

# Tentukan model
python main.py --model MiMo-Reasoning

# Atur system prompt kustom
python main.py --system "Kamu adalah asisten coding yang membantu"

# Nonaktifkan streaming
python main.py --no-stream

# Tampilkan bantuan
python main.py --help
```

---

## 🛠️ Tech Stack

| Package | Fungsi |
|---------|--------|
| `openai` | API client untuk MiMo |
| `rich` | Formatting dan warna terminal |
| `python-dotenv` | Manajemen environment variable |
| `prompt_toolkit` | Penanganan input yang lebih baik |

---

## 📝 Tentang

Dibuat sebagai bagian dari **Xiaomi MiMo Orbit 100T Creator Program**.

---

## 📄 Lisensi

Proyek ini dilisensikan di bawah [MIT License](LICENSE).

---

<div align="center">

Dibuat dengan ❤️ oleh [zqwx-l](https://github.com/zqwx-l)

</div>
