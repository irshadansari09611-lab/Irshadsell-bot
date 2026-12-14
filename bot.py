from flask import Flask
import threading
import os

app = Flask(__name__)
@app.route('/')
def home():
    return "Bot Chal Raha Hai! 🔥"

def run_web():
    port = int(os.environ.get("PORT", 10000))
    app.run(host="0.0.0.0", port=port)

threading.Thread(target=run_web).start()import telebot
from telebot.types import InlineKeyboardMarkup, InlineKeyboardButton

# YAHAN APNA NAYA TOKEN DAALNA - PURANA WALA MAT DAALNA
TOKEN = "9101927390:AAEN2K8poMrkAvt2mIz73ODH3vMPYP3W0tI"
ADMIN_ID = 8039795035  # Apni ID @userinfobot se leke yahan daal

# Tera UPI
UPI_ID = "9205475836@fam"

bot = telebot.TeleBot(TOKEN)

PRODUCTS = {
    "100_diamond": {"name": "💎 100 Diamond", "price": 90},
    "310_diamond": {"name": "💎 310 Diamond", "price": 250},
    "520_diamond": {"name": "💎 520 Diamond", "price": 400},
}

user_data = {}

@bot.message_handler(commands=['start'])
def start(message):
    markup = InlineKeyboardMarkup()
    for key, p in PRODUCTS.items():
        markup.add(InlineKeyboardButton(f"{p['name']} - ₹{p['price']}", callback_data=f"prod_{key}"))
    bot.send_message(message.chat.id, "🔥 Welcome to Arsh Sell Bot!\n\nKya chahiye bhai? Product chuno 👇", reply_markup=markup)

@bot.callback_query_handler(func=lambda call: call.data.startswith("prod_"))
def choose_product(call):
    key = call.data.replace("prod_", "")
    user_data[call.from_user.id] = {"product": key}
    markup = InlineKeyboardMarkup()
    for qty in [1, 2, 3, 5]:
        markup.add(InlineKeyboardButton(f"{qty} x", callback_data=f"qty_{qty}"))
    p = PRODUCTS[key]
    bot.send_message(call.message.chat.id, f"Tu ne chuna: {p['name']} - ₹{p['price']}\n\nKitna chahiye bhai? 👇", reply_markup=markup)

@bot.callback_query_handler(func=lambda call: call.data.startswith("qty_"))
def choose_qty(call):
    qty = int(call.data.replace("qty_", ""))
    data = user_data.get(call.from_user.id, {})
    p = PRODUCTS[data["product"]]
    total = p["price"] * qty
    data["qty"] = qty
    data["total"] = total

    # UPI Payment Link - Click karte hi Payment App khulega
    pay_link = f"upi://pay?pa={UPI_ID}&pn=Arsh&am={total}&cu=INR"
    
    bot.send_message(call.message.chat.id, f"✅ Order Confirm!\n\nProduct: {p['name']}\nQuantity: {qty}\nTotal: ₹{total}\n\n1. Is UPI pe paise bhej de:\n`{UPI_ID}`\n\n2. Ya is Link pe click kar:\n{pay_link}\n\n3. Phir Payment ka Screenshot + Apni Free Fire UID yahan bhej de!", parse_mode="Markdown")

@bot.message_handler(content_types=['photo'])
def get_screenshot(message):
    data = user_data.get(message.from_user.id, {})
    p = PRODUCTS.get(data.get("product", ""), {"name": "Unknown"})
    bot.send_message(message.chat.id, "✅ Screenshot mil gaya bhai! Check karke Diamond bhejta hu! 🔥")
    try:
        bot.send_message(ADMIN_ID, f"🔔 Naya Order!\nUser: @{message.from_user.username}\nProduct: {p['name']}\nQty: {data.get('qty')}\nTotal: ₹{data.get('total')}")
        bot.forward_message(ADMIN_ID, message.chat.id, message.message_id)
    except:
        pass

print("Bot Chal Gaya...")
bot.infinity_polling()
