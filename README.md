🌐 [Bahasa Indonesia](README_ID.md)

# 🤖 MiMo Chat CLI

<div align="center">

[![Python](https://img.shields.io/badge/Python-3.8%2B-blue?style=for-the-badge&logo=python&logoColor=white)](https://python.org)
[![License](https://img.shields.io/badge/License-MIT-green?style=for-the-badge)](LICENSE)
[![MiMo](https://img.shields.io/badge/Powered%20by-Xiaomi%20MiMo-orange?style=for-the-badge)](https://api.xiaomimimo.com)
[![Creator Program](https://img.shields.io/badge/Xiaomi%20MiMo-Orbit%20100T%20Creator-red?style=for-the-badge)](https://xiaomimimo.com)

**A terminal chatbot powered by Xiaomi MiMo AI — streaming, colorful, and intuitive.**

*Built for the **Xiaomi MiMo Orbit 100T Creator Program** 🚀*

</div>

---

## ✨ Features

- 🌊 **Streaming Response** — Real-time token streaming for a natural chat experience
- 🎨 **Syntax Highlighting** — Beautiful code highlighting in terminal
- 💬 **Conversation History** — Maintains context throughout your session
- 🌈 **Terminal Colors** — Rich, colorful output using the Rich library
- ⚡ **Slash Commands** — Quick actions with intuitive commands
- 💾 **Save Chat** — Export your conversations for later reference
- ⚙️ **Easy Configuration** — Simple `.env` file setup
- 📦 **Portable** — Lightweight and easy to run anywhere

---

## 🎮 Slash Commands

| Command | Description |
|---------|-------------|
| `/help` | Show available commands |
| `/clear` | Clear conversation history |
| `/exit` | Exit the application |
| `/quit` | Exit the application |
| `/save` | Save conversation to file |
| `/history` | Show conversation history |
| `/model` | Change or display current model |
| `/system` | Set system prompt |

---

## 🚀 Installation

```bash
# Clone the repository
git clone https://github.com/zqwx-l/mimo-chat-cli.git
cd mimo-chat-cli

# Create virtual environment
python -m venv venv
source venv/bin/activate  # Linux/Mac
# venv\Scripts\activate   # Windows

# Install dependencies
pip install -r requirements.txt

# Configure environment
cp .env.example .env
# Edit .env and add your MiMo API key
```

---

## 💻 Usage

```bash
# Run with default settings
python main.py

# Specify a model
python main.py --model MiMo-Reasoning

# Set a custom system prompt
python main.py --system "You are a helpful coding assistant"

# Disable streaming
python main.py --no-stream

# Show help
python main.py --help
```

---

## 🛠️ Tech Stack

| Package | Purpose |
|---------|---------|
| `openai` | API client for MiMo |
| `rich` | Terminal formatting and colors |
| `python-dotenv` | Environment variable management |
| `prompt_toolkit` | Enhanced input handling |

---

## 📝 About

Built as part of the **Xiaomi MiMo Orbit 100T Creator Program**.

---

## 📄 License

This project is licensed under the [MIT License](LICENSE).

---

<div align="center">

Made with ❤️ by [zqwx-l](https://github.com/zqwx-l)

</div>
