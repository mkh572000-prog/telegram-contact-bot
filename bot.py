from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, MessageHandler, filters, ContextTypes

import os
TOKEN = os.getenv("TOKEN")

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("أهلاً 👋 ابعت رسالتك وسيتم توصيلها للإدارة")

async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_message = update.message.text
    user_name = update.message.from_user.username

    admin_id = 897604723  # حط ID تبعك هون

    await context.bot.send_message(
        chat_id=admin_id,
        text=f"📩 رسالة جديدة من @{user_name}:\n{user_message}"
    )

    await update.message.reply_text("✅ تم إرسال رسالتك")

app = ApplicationBuilder().token(TOKEN).build()

app.add_handler(CommandHandler("start", start))
app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))

app.run_polling()