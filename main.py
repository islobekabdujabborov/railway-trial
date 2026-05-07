from telebot import TeleBot

TOKEN = '8665067075:AAEKGgBWlWYw0eu-jn-4ugfyx1aRRwA_6Bc'

bot = TeleBot(TOKEN)

@bot.message_handler(commands=['start'])
def start(message):
    bot.send_message(message.chat.id, "hello")
    
    
    

bot.polling()