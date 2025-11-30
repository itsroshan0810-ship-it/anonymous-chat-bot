import telebot
from telebot.types import Message

BOT_TOKEN = "8590970182:AAH6aWq5N13rlzu1U74NRbLFZIMKnL9tseU"
bot = telebot.TeleBot(BOT_TOKEN)

waiting_users = {}

@bot.message_handler(commands=['start'])
def start(message: Message):
    bot.send_message(message.chat.id, 
                     "Welcome to Anonymous Chat!\n"
                     "Type /next to find a stranger.")

@bot.message_handler(commands=['next'])
def next_partner(message: Message):
    user = message.chat.id

    # Find a partner
    for u in waiting_users:
        if waiting_users[u] is None:
            waiting_users[u] = user
            waiting_users[user] = u

            bot.send_message(u, "🔗 Connected to a stranger! Say hi 👋")
            bot.send_message(user, "🔗 Connected to a stranger! Say hi 👋")
            return

    waiting_users[user] = None
    bot.send_message(user, "⏳ Waiting for a partner...")

@bot.message_handler(func=lambda m: True)
def chat(message: Message):
    user = message.chat.id

    if user in waiting_users and waiting_users[user] is not None:
        partner = waiting_users[user]
        bot.send_message(partner, message.text)

bot.polling()
