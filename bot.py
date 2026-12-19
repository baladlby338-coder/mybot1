import telebot
import os
from flask import Flask
TOKEN = os.environ.get("BOT_TOKEN")
bot = telebot.TeleBot(TOKEN)
app = Flask(__name__)
@app.route(chr(47))
def home():
    return chr(66)+chr(111)+chr(116)+chr(32)+chr(105)+chr(115)+chr(32)+chr(114)+chr(117)+chr(110)+chr(110)+chr(105)+chr(110)+chr(103)
@bot.message_handler(commands=[chr(115)+chr(116)+chr(97)+chr(114)+chr(116)])
def start(message):
    bot.reply_to(message, chr(65)+chr(104)+chr(108)+chr(97))
@bot.message_handler(func=lambda message: True)
def echo(message):
    bot.reply_to(message, message.text)
if __name__ == chr(95)+chr(95)+chr(109)+chr(97)+chr(105)+chr(110)+chr(95)+chr(95):
    bot.polling(none_stop=True)
