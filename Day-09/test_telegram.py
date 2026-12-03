
import os
from dotenv import load_dotenv
from telegram import Update
from telegram.ext import (
    Application,
    CommandHandler,
    ContextTypes
)

load_dotenv()

TOKEN = os.getenv("TELEGRAM_BOT_TOKEN")


async def start(
    update: Update,
    context: ContextTypes.DEFAULT_TYPE
):
    await update.message.reply_text(
        "Welcome to Medivora AI!\n"
        "Use /myid to retrieve your Telegram identity."
    )


async def myid(
    update: Update,
    context: ContextTypes.DEFAULT_TYPE
):
    user_id = update.effective_user.id
    chat_id = update.effective_chat.id

    await update.message.reply_text(
        f"User ID: {user_id}\n"
        f"Chat ID: {chat_id}"
    )


def main():

    if not TOKEN:
        raise ValueError("Telegram Bot Token is missing.")

    app = Application.builder().token(TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("myid", myid))

    print("Medivora AI Telegram verification bot is running...")

    app.run_polling()


if __name__ == "__main__":
    main()
