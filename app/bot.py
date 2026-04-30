import os
import telebot

from db import SessionLocal
from models import User

TOKEN = os.getenv("TOKEN")

bot = telebot.TeleBot(TOKEN)

@bot.message_handler(commands=['start'])
def start(message):
    db = SessionLocal()

    user = User(chat_id=message.chat.id)
    db.add(user)
    db.commit()

    bot.send_message(message.chat.id, "Ты записан в базу 🚀")

bot.polling()