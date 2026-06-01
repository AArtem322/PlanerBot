import telebot


telegram_token = "8922440470:AAHeMOrLeir_N0a9cw6j6ESGXWlYYGTazuc"
bot = telebot.TeleBot(telegram_token)


@bot.message_handler(commands=['start'])
def register_welcome(message):
    bot.send_message(message.chat.id, "Приветствую, я Бот, который поможет тебе не забыть о чем-то важном!")
