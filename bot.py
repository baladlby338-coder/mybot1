import os
import threading
from flask import Flask
import telebot

TOKEN = os.getenv("BOT_TOKEN")
bot = telebot.TeleBot(TOKEN)

app = Flask(__name__)

@app.route(chr(47))
def home():
    return "Bot is running!"

@bot.message_handler(commands=[ start ])
def start(m):
    bot.reply_to(m, "اهلا ! البوت شغال ✅")

@bot.message_handler(func=lambda m: True)
def echo(m):
    bot.reply_to(m, "وصلتني رسالتك: " + m.text)

def run_bot():
    bot.polling(non_stop=True)

if __name__ == "__main__":
    threading.Thread(target=run_bot).start()
    port = int(os.environ.get("PORT", 10000))
    app.run(host="0.0.0.0", port=port)
