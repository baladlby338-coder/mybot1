from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import Application, CommandHandler, CallbackQueryHandler, MessageHandler, filters, ContextTypes

TOKEN = "8273203399:AAFGZJ3oT2IQ18_FelqW7YW7KAafNKb8QYA"
SHAM_ID = "971fc20647094af3c4fcf1049776088c"

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    keyboard = [
        [InlineKeyboardButton("💳 شحن الرصيد - شام كاش", callback_data="charge")],
        [InlineKeyboardButton("انشاء حساب", callback_data="create")],
        [InlineKeyboardButton("سحب الحساب", callback_data="withdraw")],
        [InlineKeyboardButton("سحب من البوت", callback_data="withdraw_bot")],
        [InlineKeyboardButton("موقع ايشانسي", url="https://www.ichancy.com/ar")],
        [InlineKeyboardButton("📱 تحميل تطبيق ايشانسي", url="https://android.betcoapps.com/novichok/ichancy_com/ichancy_com.apk")],
        [InlineKeyboardButton("قناة ايفون والاموال", url="https://t.me/Aliblbe")],
    ]
    await update.message.reply_text("اهلا فيك بوكيل الشحن الادلبي، اختار:", reply_markup=InlineKeyboardMarkup(keyboard))

async def button(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()
    data = query.data
    if data == "charge":
        try:
            with open("shamcash.jpg", "rb") as photo:
                await query.message.reply_photo(photo, caption=f"حول على شام كاش\nالاسم: soriy\nال
