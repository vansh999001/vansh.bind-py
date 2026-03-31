import requests
import json
import hashlib
from telegram import Update
from telegram.ext import Application, CommandHandler, MessageHandler, filters, ContextTypes

# 🔑 BOT TOKEN yaha daal (NEW TOKEN use karna)
BOT_TOKEN = "8713885153:AAGfo0-RUmIQiywrlX6N7BFZR-14mYyKECQ"

# 👤 apni Telegram ID daal (warna Unauthorized aayega)
AUTHORIZED_USERS = [123456789]

BASE_URL = "https://100067.connect.garena.com"
HEADERS = {
    "User-Agent": "GarenaMSDK/4.0.39",
    "Content-Type": "application/x-www-form-urlencoded"
}
APP_ID = "100067"

# ---------- FUNCTIONS ----------
def get_bind_info(access_token):
    url = f"{BASE_URL}/game/account_security/bind:get_bind_info"
    params = {"app_id": APP_ID, "access_token": access_token}
    return requests.get(url, headers=HEADERS, params=params)

# ---------- TELEGRAM COMMANDS ----------
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if update.effective_user.id not in AUTHORIZED_USERS:
        await update.message.reply_text("❌ Unauthorized")
        return
    
    await update.message.reply_text(
        "🔥 Garena Bot Ready\n\n"
        "Commands:\n"
        "/bindinfo - Check bind info\n\n"
        "👉 Command ke baad token bhejna"
    )

async def bindinfo(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if update.effective_user.id not in AUTHORIZED_USERS:
        return
    
    await update.message.reply_text("📧 Access Token bhejo")

# ---------- MESSAGE HANDLER ----------
async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if update.effective_user.id not in AUTHORIZED_USERS:
        return
    
    access_token = update.message.text.strip()
    await update.message.reply_text("🔄 Checking...")

    try:
        r = get_bind_info(access_token)
        if r.status_code == 200:
            data = r.json()
            msg = json.dumps(data, indent=2)
            
            if len(msg) > 4000:
                msg = msg[:3900] + "\n... (cut)"

            await update.message.reply_text(f"✅ Result:\n```\n{msg}\n```")
        else:
            await update.message.reply_text(f"❌ Error {r.status_code}")
    except Exception as e:
        await update.message.reply_text(f"❌ Error: {str(e)}")

# ---------- BOT START ----------
def main():
    print("🚀 Bot Running...")

    app = Application.builder().token(BOT_TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("bindinfo", bindinfo))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))

    app.run_polling()

if __name__ == "__main__":
    main()