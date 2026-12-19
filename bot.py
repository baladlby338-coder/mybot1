from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import ApplicationBuilder, CommandHandler, CallbackQueryHandler, ContextTypes, MessageHandler, filters

TOKEN =TOKEN = "8273203399:AAFGZJ3oT2IQ18_FelqW7YW7KAafNKb8QYA"
ADMIN = "@Aliblbe"

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = """أهلا وسهلا بك في بوت وكيل الشحن الادلبي ❤️
الرجاء اختيار طلبك من القائمة في الأسفل وشكراً.

في حال مواجهة أي مشكلة يرجى التواصل على:
@Aliblbe
❤️ بالتوفيق ❤️"""

    keyboard = [
        [InlineKeyboardButton("تعبئة حساب 💰", callback_data="topup"),
         InlineKeyboardButton("انشاء حساب 🆕", callback_data="create")],
        [InlineKeyboardButton("سحب رصيد من الحساب", callback_data="withdraw_acc"),
         InlineKeyboardButton("سحب رصيد من البوت", callback_data="withdraw_bot")],
        [InlineKeyboardButton("رابط تنزيل التطبيق 📥", url="https://android.betcoapps.com/novichok/ichancy_com/ichancy_com.apk"),
         InlineKeyboardButton("موقع ايشانسي 🌐", url="https://www.ichancy.com/ar")],
        [InlineKeyboardButton("قناة ربح ايفون والاموال 📢", callback_data="channel")],
    ]
    reply_markup = InlineKeyboardMarkup(keyboard)
    await update.message.reply_text(text, reply_markup=reply_markup)

async def button(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()
    data = query.data

    if data == "topup":
        await query.message.reply_text("💰 تعبئة حساب\n\nابعت رقم حسابك والمبلغ، وسيتم التواصل معك من قبل الادارة: @Aliblbe")
    elif data == "create":
        await query.message.reply_text("🆕 انشاء حساب\n\nابعت اسمك الكامل ورقمك، وسيتم انشاء حسابك والتواصل معك: @Aliblbe")
    elif data == "withdraw_acc":
        await query.message.reply_text("سحب رصيد من الحساب\n\nابعت رقم حسابك والمبلغ المراد سحبه: @Aliblbe")
    elif data == "withdraw_bot":
        await query.message.reply_text("سحب رصيد من البوت\n\nابعت المبلغ المراد سحبه: @Aliblbe")
    elif data == "channel":
        await query.message.reply_text("قناة ربح ايفون والاموال 📢\n\nتابعنا على القناة للمزيد من العروض")

async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("تم استلام رسالتك ✅ سيتم التواصل معك قريباً من قبل الادارة: @Aliblbe")

def main():
    app = ApplicationBuilder().token(TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CallbackQueryHandler(button))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))
    app.run_polling()

if __name__ == "__main__":
    main()
