import telebot
from telebot.types import InlineKeyboardMarkup, InlineKeyboardButton, ReplyKeyboardMarkup, KeyboardButton
import sqlite3

# ⚠️ توکن ربات فروشگاهی رو اینجا بذار
TOKEN = "9122793196:AAG5sQtTADGZ8w14bE9Fdrhofb2vGBV9tik"
bot = telebot.TeleBot(TOKEN)

ADMIN_ID = 8933484035 # آیدی عددی خودت (ادمین)

# --- ساخت دیتابیس ---
conn = sqlite3.connect('shop_database.db', check_same_thread=False)
cursor = conn.cursor()
cursor.execute('''
    CREATE TABLE IF NOT EXISTS products (
        id INTEGER PRIMARY KEY,
        name TEXT,
        price TEXT
    )
''')
cursor.execute('''
    CREATE TABLE IF NOT EXISTS orders (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        user_id INTEGER,
        username TEXT,
        product_name TEXT,
        phone TEXT
    )
''')
# اضافه کردن یه محصول تستی اگه دیتابیس خالیه
cursor.execute("SELECT COUNT(*) FROM products")
if cursor.fetchone()[0] == 0:
    cursor.execute("INSERT INTO products (name, price) VALUES (?, ?)", ("🎧 هندزفری بلوتوث", "450,000 تومان"))
    cursor.execute("INSERT INTO products (name, price) VALUES (?, ?)", ("⌚ ساعت هوشمند", "1,200,000 تومان"))
    cursor.execute("INSERT INTO products (name, price) VALUES (?, ?)", ("🔋 پاوربانک 20,000", "800,000 تومان"))
conn.commit()

# --- منوی اصلی ---
def main_menu():
    markup = ReplyKeyboardMarkup(resize_keyboard=True)
    markup.add(KeyboardButton("🛍️ مشاهده محصولات"))
    markup.add(KeyboardButton("📞 پشتیبانی"))
    return markup

@bot.message_handler(commands=['start'])
def send_welcome(message):
    bot.send_message(
        message.chat.id, 
        f"سلام {message.from_user.first_name} عزیز! 👋\nبه فروشگاه ما خوش آمدید.\nبرای دیدن محصولات روی دکمه زیر کلیک کنید.", 
        reply_markup=main_menu()
    )

# --- نمایش محصولات ---
@bot.message_handler(func=lambda message: message.text == "🛍️ مشاهده محصولات")
def show_products(message):
    cursor.execute("SELECT id, name, price FROM products")
    products = cursor.fetchall()
    
    bot.send_message(message.chat.id, "📦 <b>لیست محصولات ما:</b>\n", parse_mode="HTML")
    
    for p in products:
        p_id, name, price = p
        text = f"<b>{name}</b>\n💰 قیمت: {price}"
        markup = InlineKeyboardMarkup()
        markup.add(InlineKeyboardButton("🛒 خرید این محصول", callback_data=f"buy_{p_id}"))
        bot.send_message(message.chat.id, text, reply_markup=markup, parse_mode="HTML")

# --- فرآیند خرید ---
@bot.callback_query_handler(func=lambda call: call.data.startswith("buy_"))
def process_buy(call):
    product_id = call.data.split("_")[1]
    cursor.execute("SELECT name FROM products WHERE id = ?", (product_id,))
    product_name = cursor.fetchone()[0]
    
    bot.answer_callback_query(call.id, "در حال ثبت سفارش...")
    
    msg = bot.send_message(call.message.chat.id, f"شما محصول <b>{product_name}</b> رو انتخاب کردید.\nلطفاً <b>شماره تماس</b> خودتون رو وارد کنید:", parse_mode="HTML")
    bot.register_next_step_handler(msg, save_order, product_name)

def save_order(message, product_name):
    phone = message.text
    user_id = message.from_user.id
    username = message.from_user.username if message.from_user.username else "ندارد"
    
    # ذخیره در دیتابیس
    cursor.execute("INSERT INTO orders (user_id, username, product_name, phone) VALUES (?, ?, ?, ?)", (user_id, username, product_name, phone))
    conn.commit()
    
    bot.send_message(message.chat.id, "✅ سفارش شما با موفقیت ثبت شد! همکاران ما به زودی با شما تماس می‌گیرند.", reply_markup=main_menu())
    
    # ارسال نوتیفیکیشن برای ادمین (خودت)
    admin_text = (
        f"🔔 <b>سفارش جدید!</b>\n"
        f"━━━━━━━━━━━━━━━━━━\n"
        f"📦 محصول: {product_name}\n"
        f"📞 تلفن: {phone}\n"
        f"👤 خریدار: {username} (ID: {user_id})"
    )
    bot.send_message(ADMIN_ID, admin_text, parse_mode="HTML")

@bot.message_handler(func=lambda message: message.text == "📞 پشتیبانی")
def support(message):
    bot.send_message(message.chat.id, "برای ارتباط با پشتیبانی به آیدی @YourSupport پیام بدید.")

print("ربات فروشگاهی روشن شد...")
bot.infinity_polling()
