from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import ApplicationBuilder, CommandHandler, CallbackQueryHandler, ContextTypes, MessageHandler, filters

TOKEN = "8273203399:AAFEEI7zg6PmsPWP1Dt7N3mFDoyNj59huHk"
ADMIN = "@Aliblbe"

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = """أهلا وسهلا بك في بوت وكيل الشحن الادلبي ❤️
الرجاء اختيار طلبك من القائمة في الأسفل وشكراً.

في حال مواجهة أي مشكلة يرجى التواصل على:
@يوزرك_انت

❤️ بالتوفيق ❤️"""

    keyboard = [
        [InlineKeyboardButton("تعبئة حساب 💰", callback_data="topup"),
         InlineKeyboardButton("انشاء حساب 🆕", callback_data="create")],
        [InlineKeyboardButton("سحب رصيد من الحساب", callback_data="withdraw_acc"),
         InlineKeyboardButton("سحب رصيد من البوت", callback_data="withdraw_bot")],
        [InlineKeyboardButton("رابط تنزيل التطبيق 📥", callback_data="download"),
         InlineKeyboardButton("موقع ايشانسي 🌐", callback_data="website")],
        [InlineKeyboardButton("قناة ربح ايفون والاموال 📢", callback_data="channel")
