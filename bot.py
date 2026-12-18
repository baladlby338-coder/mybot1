import os
import telebot

TOKEN = os.getenv(8273203399:AAFEEI7zg6PmsPWP1Dt7N3mFDoyNj59huHk)
bot = telebot.TeleBot(TOKEN)

@bot.message_handler(commands=[ start ])
def start(m):
    bot.reply_to(m, "اهلا! البوت شغال ✅")

@bot.message_handler(func=lambda m: True)
def echo(m):
    bot.reply_to(m, "وصلتني رسالتك: " + m.text)

bot.polling(none_stop=True)
