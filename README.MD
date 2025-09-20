# 🌍 Multi-Language Translator Bot for Telegram

A **professional Telegram bot** that can translate text between **any language supported by Google Translate**. Users can select source and target languages using buttons or search for any language quickly.

---

## Features ✅

- 🌐 **Supports all Google Translate languages** (>100 languages)
- 🔄 **Change languages anytime** with `/language`
- 🔍 **Search for your desired language** to skip long pagination
- 🤖 **Auto-detect source language** (optional, can be enabled)
- 💬 **Instant translation** of user messages
- 🖥️ Easy to run and deploy locally or on a server

---

## Demo

1. Start the bot with `/start`
2. Choose **source language** (or search)
3. Choose **target language** (or search)
4. Send any text to translate 🌍
5. Change languages anytime with `/language`
---

## Installation ⚡

1. Clone this repository:

   ```bash
   git clone https://github.com/AmirRezaiyan/telegram-translate-bot.git
   cd telegram-translate-bot

## 2. Install dependencies

```bash
pip install python-telegram-bot==20.3 deep-translator
```

## 3. Configure your bot token

Open `bot.py` and insert your Telegram Bot Token:

```python
TOKEN = "YOUR_TELEGRAM_BOT_TOKEN"
```

## 4. Run the bot

```bash
py bot.py
```

## Usage 📝

* Send `/start` to begin
* Use buttons to select source and target languages
* Use **Search** to quickly find any language
* Send any text to translate
* Use `/language` to reset or change languages

## Supported Languages 🌐

All languages supported by Google Translate are available.
Languages are listed by English name (you can search using native names if you want).

## Contributing 🤝

Contributions are welcome! You can:

* Add voice translation
* Store translation history per user
* Improve UI with flags and better buttons

## License 📄

MIT License – free to use, modify, and distribute.
