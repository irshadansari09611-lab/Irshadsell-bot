from flask import Flask
import threading
import os
import telebot
from telebot import types

BOT_TOKEN = "9109434001:AAEBYToGCokbiENzrSWTCKBMc10Y55FyQJ0"
ADMIN_ID = 8039795035
UPI_ID = "9205475836@yesfam"

bot = telebot.TeleBot(BOT_TOKEN)

app = Flask(__name__)

@app.route('/')
def home():
    return "Bot Chal Raha Hai!"

def run_web():
    port = int(os.environ.get("PORT", 10000))
    app.run(host="0.0.0.0", port=port)

threading.Thread(target=run_web).start()

@bot.message_handler(commands=['start'])
def start(message):
    markup = types.InlineKeyboardMarkup(row_width=2)
    btn1 = types.InlineKeyboardButton("Buy Account", callback_data="buy")
    btn2 = types.InlineKeyboardButton("Support", callback_data="support")
    markup.add(btn1, btn2)
    bot.send_message(message.chat.id, "Welcome Bhai! Neeche Buy Dabao", reply_markup=markup)

@bot.callback_query_handler(func=lambda call: True)
def callback(call):
    if call.data == "buy":
        markup = types.InlineKeyboardMarkup()
        b1 = types.InlineKeyboardButton("Netflix - 99", callback_data="netflix")
        b2 = types.InlineKeyboardButton("Prime - 99", callback_data="prime")
        markup.add(b1, b2)
        bot.send_message(call.message.chat.id, "Konsa Account Chahiye?", reply_markup=markup)
    elif call.data in ["netflix", "prime"]:
        bot.send_message(call.message.chat.id, f"Tumne {call.data} chuna! Payment karo is UPI pe: {UPI_ID} Payment ke baad Screenshot bhej do!")
    elif call.data == "support":
        bot.send_message(call.message.chat.id, "Support ke liye Admin ko Message karo!")

@bot.message_handler(content_types=['photo'])
def photo(message):
    bot.send_message(message.chat.id, "Screenshot mil gaya! Admin check karke Account bhej dega!")
    bot.forward_message(ADMIN_ID, message.chat.id, message.message_id)
    bot.send_message(ADMIN_ID, f"New Payment! User: @{message.from_user.username} ID: {message.from_user.id}")

@bot.message_handler(func=lambda m: True)
def all_msg(message):
    bot.send_message(message.chat.id, "Bhai /start dabao!")

print("Bot Chal Gaya...")
bot.infinity_polling()
