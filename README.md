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

## 📸 Screenshot

```
╔══════════════════════════════════════════════════════════════╗
║           🤖  MiMo Chat CLI  —  Powered by Xiaomi           ║
║                    Model: MiMo-7B-RL                         ║
╚══════════════════════════════════════════════════════════════╝

  Type your message and press Enter to chat.
  Use /help to see available commands.

──────────────────────────────────────────────────────────────

 You  ▶  Explain bubble sort in Python

 MiMo ▶  Sure! Here's bubble sort in Python:

         ```python
         def bubble_sort(arr):
             n = len(arr)
             for i in range(n):
                 for j in range(0, n-i-1):
                     if arr[j] > arr[j+1]:
                         arr[j], arr[j+1] = arr[j+1], arr[j]
             return arr
         ```

         Bubble sort works by repeatedly swapping adjacent
         elements that are in the wrong order. Time complexity
         is O(n²) in worst case.

──────────────────────────────────────────────────────────────
 You  ▶  _
```

---

## ✨ Fitur

| Fitur | Deskripsi |
|-------|-----------|
| 🌊 **Streaming Response** | Jawaban muncul real-time karakter demi karakter |
| 🎨 **Syntax Highlighting** | Code block otomatis diwarnai dengan Pygments |
| 💬 **Conversation History** | Konteks percakapan dijaga sepanjang sesi |
| 🎭 **Warna Terminal** | UI berwarna yang nyaman di mata |
| ⌨️ **Slash Commands** | `/help` `/clear` `/exit` `/save` `/model` `/history` |
| 💾 **Save Chat** | Simpan percakapan ke file Markdown |
| 🔧 **Konfigurasi Mudah** | Cukup set API key di `.env` |
| 📦 **Portable** | Satu file `main.py`, langsung jalan |

---

## 📋 Slash Commands

| Command | Fungsi |
|---------|--------|
| `/help` | Tampilkan daftar perintah |
| `/clear` | Bersihkan layar & reset history |
| `/exit` atau `/quit` | Keluar dari program |
| `/save [filename]` | Simpan chat ke file Markdown |
| `/history` | Tampilkan riwayat percakapan |
| `/model [name]` | Lihat atau ganti model AI |
| `/system [prompt]` | Atur system prompt |

---

## 🚀 Instalasi

### 1. Clone Repository

```bash
git clone https://github.com/yourusername/mimo-chat-cli.git
cd mimo-chat-cli
```

### 2. Buat Virtual Environment (disarankan)

```bash
python -m venv venv
source venv/bin/activate        # Linux/Mac
# atau
venv\Scripts\activate           # Windows
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Konfigurasi API Key

```bash
cp .env.example .env
```

Lalu edit `.env` dan isi API key Anda:

```env
MIMO_API_KEY=your_actual_api_key_here
MIMO_MODEL=MiMo-7B-RL
```

> **Cara dapat API Key:** Daftar di [api.xiaomimimo.com](https://api.xiaomimimo.com) dan buat API key baru.

---

## 💻 Penggunaan

### Jalankan Chatbot

```bash
python main.py
```

### Dengan opsi custom:

```bash
# Ganti model
python main.py --model MiMo-7B-RL

# Set system prompt custom
python main.py --system "Kamu adalah asisten coding expert Python"

# Nonaktifkan streaming
python main.py --no-stream

# Lihat semua opsi
python main.py --help
```

### Contoh Percakapan

```
 You  ▶  Buatkan fungsi Python untuk cek bilangan prima

 MiMo ▶  Berikut fungsi untuk mengecek bilangan prima:

         ```python
         def is_prime(n: int) -> bool:
             """Check if a number is prime."""
             if n < 2:
                 return False
             if n == 2:
                 return True
             if n % 2 == 0:
                 return False
             for i in range(3, int(n**0.5) + 1, 2):
                 if n % i == 0:
                     return False
             return True
         ```

         Fungsi ini menggunakan trial division hingga √n
         sehingga efisien untuk angka tidak terlalu besar.
```

---

## 🗂️ Struktur Project

```
mimo-chat-cli/
├── main.py              # 🎯 Aplikasi utama
├── requirements.txt     # 📦 Dependencies
├── .env.example         # ⚙️  Contoh konfigurasi
├── setup.py             # 🔧 Package setup
├── .gitignore           # 🚫 Git ignore rules
├── README.md            # 📖 Dokumentasi ini
└── examples/
    ├── basic_chat.py    # 💬 Contoh chat sederhana
    └── streaming_demo.py # 🌊 Demo streaming
```

---

## ⚙️ Konfigurasi Lengkap

File `.env` mendukung variabel berikut:

```env
# Wajib
MIMO_API_KEY=your_api_key_here

# Opsional (sudah ada default)
MIMO_BASE_URL=https://api.xiaomimimo.com/v1
MIMO_MODEL=MiMo-7B-RL
MIMO_MAX_TOKENS=2048
MIMO_TEMPERATURE=0.7
MIMO_SYSTEM_PROMPT=You are a helpful AI assistant powered by Xiaomi MiMo.
```

---

## 🛠️ Tech Stack

- **[openai](https://github.com/openai/openai-python)** — OpenAI-compatible API client
- **[rich](https://github.com/Textualize/rich)** — Terminal formatting & syntax highlighting
- **[python-dotenv](https://github.com/theskumar/python-dotenv)** — Environment variable management
- **[prompt_toolkit](https://github.com/prompt-toolkit/python-prompt-toolkit)** — Advanced terminal input

---

## 📜 Tentang Proyek Ini

Project ini dibuat sebagai bagian dari **Xiaomi MiMo Orbit 100T Creator Program** — sebuah program komunitas untuk para developer dan kreator konten yang ingin mengeksplorasi kemampuan model AI **MiMo-7B-RL** dari Xiaomi.

MiMo (Mini Model) adalah model language AI dari Xiaomi yang dioptimalkan untuk reasoning tasks dan coding assistance, dengan performa kompetitif dibanding model-model yang jauh lebih besar.

---

## 🤝 Kontribusi

Pull request dan issue sangat disambut! Untuk perubahan besar, buka issue terlebih dahulu untuk diskusi.

---

## 📄 Lisensi

MIT License — bebas digunakan, dimodifikasi, dan didistribusikan.

---

<div align="center">

**Dibuat dengan ❤️ untuk Xiaomi MiMo Orbit 100T Creator Program**

[⭐ Star repo ini](https://github.com/yourusername/mimo-chat-cli) jika bermanfaat!

</div>
