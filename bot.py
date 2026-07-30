"""
Telegram Rewrite Bot
---------------------
Send this bot any English text and it replies with 2-3 rewritten
versions (clearer, more professional, polished).

Setup:
1. pip install -r requirements.txt
2. Set the two environment variables below (or edit them directly here)
3. Run: python bot.py
"""

import os
import logging
from telegram import Update
from telegram.ext import Application, MessageHandler, CommandHandler, ContextTypes, filters
from anthropic import Anthropic

# ---- Configuration ----
TELEGRAM_BOT_TOKEN = os.environ.get("TELEGRAM_BOT_TOKEN", "PUT_YOUR_TELEGRAM_TOKEN_HERE")
ANTHROPIC_API_KEY = os.environ.get("ANTHROPIC_API_KEY", "PUT_YOUR_ANTHROPIC_KEY_HERE")
MODEL = "claude-sonnet-4-6"

logging.basicConfig(
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    level=logging.INFO,
)
logger = logging.getLogger(__name__)

client = Anthropic(api_key=ANTHROPIC_API_KEY)

SYSTEM_PROMPT = """You rewrite text the user sends you. For every message, produce exactly 3 rewritten versions:

1. **Clearer** - same meaning, simpler and easier to read
2. **More professional** - polished tone suitable for work/business
3. **Polished** - refined, well-crafted, natural-sounding

Rules:
- Keep the original meaning and intent intact.
- Do not add commentary, explanations, or extra remarks.
- Format your reply EXACTLY like this, with no extra text before or after:

*1. Clearer*
<rewrite>

*2. More Professional*
<rewrite>

*3. Polished*
<rewrite>
"""


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    await update.message.reply_text(
        "Send me any English text and I'll rewrite it 2-3 ways: "
        "clearer, more professional, and polished. Just paste your text to begin!"
    )


async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    await update.message.reply_text(
        "Just send me a message with the text you want rewritten. "
        "I'll reply with a few polished versions to choose from."
    )


async def rewrite_text(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    user_text = update.message.text
    if not user_text or not user_text.strip():
        await update.message.reply_text("Send me some text to rewrite!")
        return

    await context.bot.send_chat_action(chat_id=update.effective_chat.id, action="typing")

    try:
        response = client.messages.create(
            model=MODEL,
            max_tokens=1000,
            system=SYSTEM_PROMPT,
            messages=[{"role": "user", "content": user_text}],
        )
        reply = "".join(
            block.text for block in response.content if block.type == "text"
        )
        await update.message.reply_text(reply, parse_mode="Markdown")
    except Exception as e:
        logger.error(f"Error calling Anthropic API: {e}")
        await update.message.reply_text(
            "Sorry, something went wrong while rewriting that. Please try again."
        )


def main() -> None:
    if TELEGRAM_BOT_TOKEN.startswith("PUT_YOUR"):
        raise SystemExit("Set TELEGRAM_BOT_TOKEN as an environment variable before running.")
    if ANTHROPIC_API_KEY.startswith("PUT_YOUR"):
        raise SystemExit("Set ANTHROPIC_API_KEY as an environment variable before running.")

    app = Application.builder().token(TELEGRAM_BOT_TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("help", help_command))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, rewrite_text))

    logger.info("Bot is starting...")
    app.run_polling()


if __name__ == "__main__":
    main()
