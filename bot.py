from telebot import TeleBot

api_key = 'bot-token'
my_id = 'your-user-integer-id'

bot = TeleBot(api_key)

while True:
    text = input("enter your words: ")
    bot.send_message(my_id, text)