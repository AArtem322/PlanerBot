import os

import telebot
from dotenv import load_dotenv
load_dotenv()
telegram_token =os.getenv("BOT_TOKEN")
bot = telebot.TeleBot(telegram_token)


@bot.message_handler(commands=['start'])
def register_welcome(message):
    bot.send_message(message.chat.id, "Приветствую, я Бот, который поможет тебе не забыть о чем-то важном!")
