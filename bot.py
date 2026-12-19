from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import Application, CommandHandler, CallbackQueryHandler, MessageHandler, filters, ContextTypes

TOKEN = "8273203399:AAHWG2X5bKVSda8j_ls-_XCNVV-HM1pSXiM"
SHAM_ID = "971fc20647094af3c4fcf1049776088c"

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    keyboard = [
        [InlineKeyboardButton("شحن الرصيد - شام كاش", callback_data="charge")],
        [InlineKeyboardButton("انشاء حساب", callback_data="create")],
        [InlineKeyboardButton("سحب الحساب", callback_data="withdraw")],
        [InlineKeyboardButton("سحب من البوت", callback_data="withdraw_bot")],
        [InlineKeyboardButton("موقع ايشانسي", url="https://www.ichancy.com/ar")],
        [InlineKeyboardButton("تحميل تطبيق ايشانسي", url="https://android.betcoapps.com/novichok/ichancy_com/ichancy_com.apk")],
        [InlineKeyboardButton("قناة ايفون والاموال", url="https://t.me/Aliblbe")],
    ]
    await update.message.reply_text("اهلا فيك بوكيل الشحن الادلبي، اختار:", reply_markup=InlineKeyboardMarkup(keyboard))

async def button(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()
    data = query.data
    if data == "charge":
        txt = "حول على شام كاش - الاسم: soriy - المعرف: " + SHAM_ID + " - بعد التحويل ابعت صورة التحويل: @Aliblbe"
        try:
            with open("shamcash.jpg", "rb") as photo:
                await query.message.reply_photo(photo, caption=txt)
        except:
            await query.edit_message_text(txt)
    elif data == "create":
        await query.edit_message_text("ابعت رقمك، وسيتم انشاء حسابك والتواصل معك: @Aliblbe")
    elif data == "withdraw":
        await query.edit_message_text("ابعت رقم حسابك والمبلغ المراد سحبه: @Aliblbe")
    elif data == "withdraw_bot":
        await query.edit_message_text("ابعت المبلغ المراد سحبه من البوت: @Aliblbe")

async def message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("تم استلام رسالتك، سيتم التواصل معك بشكل مباشر من قبل الادارة: @Aliblbe")

def main():
    app = Application.builder().token(TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CallbackQueryHandler(button))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, message))
    app.run_polling()

if __name__ == "__main__":
    main()
