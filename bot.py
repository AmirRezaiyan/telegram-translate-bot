from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import (
    Application,
    CommandHandler,
    CallbackQueryHandler,
    MessageHandler,
    ContextTypes,
    filters
)
from deep_translator import GoogleTranslator

TOKEN = "YOUR_TELEGRAM_BOT_TOKEN"

user_settings = {}

translator_instance = GoogleTranslator(source='auto', target='en')
LANGUAGES = translator_instance.get_supported_languages(as_dict=True)
LANGUAGE_NAMES = list(LANGUAGES.keys())
ITEMS_PER_PAGE = 6

def build_language_keyboard(page=0, step="source"):
    start_idx = page * ITEMS_PER_PAGE
    end_idx = start_idx + ITEMS_PER_PAGE
    languages_page = LANGUAGE_NAMES[start_idx:end_idx]

    buttons = [
        [InlineKeyboardButton(lang.title(), callback_data=f"{step}:{LANGUAGES[lang]}")]
        for lang in languages_page
    ]

    buttons.append([InlineKeyboardButton("🔍 Search Language", callback_data=f"search:{step}")])

    pagination = []
    if page > 0:
        pagination.append(InlineKeyboardButton("⬅ Prev", callback_data=f"page:{step}:{page-1}"))
    if end_idx < len(LANGUAGE_NAMES):
        pagination.append(InlineKeyboardButton("Next ➡", callback_data=f"page:{step}:{page+1}"))

    if pagination:
        buttons.append(pagination)

    return InlineKeyboardMarkup(buttons)

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_id = update.message.from_user.id
    user_settings[user_id] = {"step": "select_source", "source_lang": None, "target_lang": None, "searching": False}

    await update.message.reply_text(
        "👋 Welcome to the Multi-Language Translator Bot!\n\nPlease select the **source language**:",
        reply_markup=build_language_keyboard(0, step="source")
    )

async def change_language(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_id = update.message.from_user.id
    user_settings[user_id] = {"step": "select_source", "source_lang": None, "target_lang": None, "searching": False}
    await update.message.reply_text(
        "🔄 Choose a new **source language**:",
        reply_markup=build_language_keyboard(0, step="source")
    )

async def button_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()
    user_id = query.from_user.id

    data = query.data

    if data.startswith("page:"):
        _, step, new_page = data.split(":")
        await query.edit_message_reply_markup(reply_markup=build_language_keyboard(int(new_page), step))
        return

    if data.startswith("search:"):
        _, step = data.split(":")
        user_settings[user_id]["searching"] = step
        await query.edit_message_text("🔍 Please type the language name you want:")
        return

    if data.startswith("source:") or data.startswith("target:"):
        step, lang_code = data.split(":")
        user_settings[user_id][f"{step}_lang"] = lang_code
        if step == "source":
            user_settings[user_id]["step"] = "select_target"
            await query.edit_message_text(
                f"🌍 Source language selected: `{lang_code}`\n\nNow choose the **target language**:",
                parse_mode="Markdown",
                reply_markup=build_language_keyboard(0, step="target")
            )
        else:
            user_settings[user_id]["step"] = "ready"
            await query.edit_message_text(
                f"✅ Languages are set!\nSource: `{user_settings[user_id]['source_lang']}`\n"
                f"Target: `{user_settings[user_id]['target_lang']}`\n\nNow send me any text to translate.\n"
                "🔄 Use /language anytime to change languages.",
                parse_mode="Markdown"
            )
        return

async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_id = update.message.from_user.id
    text = update.message.text.strip()

    if user_id in user_settings and user_settings[user_id].get("searching"):
        step = user_settings[user_id]["searching"]
        lang_input = text.lower()
        if lang_input in LANGUAGES:
            user_settings[user_id][f"{step}_lang"] = LANGUAGES[lang_input]
            user_settings[user_id]["searching"] = False
            if step == "source":
                user_settings[user_id]["step"] = "select_target"
                await update.message.reply_text(
                    f"🌍 Source language selected: `{LANGUAGES[lang_input]}`\nNow choose the target language:",
                    reply_markup=build_language_keyboard(0, step="target"),
                    parse_mode="Markdown"
                )
            else:
                user_settings[user_id]["step"] = "ready"
                await update.message.reply_text(
                    f"✅ Languages are set!\nSource: `{user_settings[user_id]['source_lang']}`\n"
                    f"Target: `{user_settings[user_id]['target_lang']}`\n\nSend any text to translate.",
                    parse_mode="Markdown"
                )
        else:
            await update.message.reply_text("❌ Language not found, please try again.")
        return

    if user_id not in user_settings or user_settings[user_id]["step"] != "ready":
        await update.message.reply_text("⚠️ Please set source and target languages first using /start or /language.")
        return

    source = user_settings[user_id]["source_lang"]
    target = user_settings[user_id]["target_lang"]

    try:
        translated = GoogleTranslator(source=source, target=target).translate(text)
        await update.message.reply_text(f"🌍 **Translated ({source} → {target}):**\n{translated}", parse_mode="Markdown")
    except Exception as e:
        await update.message.reply_text(f"❌ Error: {e}")

def main():
    app = Application.builder().token(TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("language", change_language))
    app.add_handler(CallbackQueryHandler(button_handler))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))

    print("🤖 Bot is running...")
    app.run_polling()

if __name__ == "__main__":
    main()
