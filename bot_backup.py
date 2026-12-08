
import telebot
from telebot.types import InlineKeyboardMarkup, InlineKeyboardButton
import os
import re
import requests
import base64
import sqlite3
from dotenv import load_dotenv

# بارگذاری توکن از فایل .env
TOKEN = "8888900886:AAEN9YwCswrgIbomupfbdEdUdPndADeC0XA"

if not TOKEN:
    print("❌ خطا: توکن پیدا نشد! فایل .env رو چک کن.")
    exit()

bot = telebot.TeleBot(TOKEN)

ADMINS = [8933484035, -1003495586611]
CONFIG_FILE = "config.txt"
USERS_FILE = "users.txt"
INVITES_FILE = "invites.txt"

WEBSITE_URL = "https://t.me/YourChannel"
PANEL_URL = "https://google.com"
SUPPORT_URL = "https://t.me/YourSupport"

# ⚠️ لینک‌های کانفیگ خودت رو اینجا بذار
VLESS_LINK = "vless://..."
TROJAN_LINK = "trojan://..."
V2BOX_API_KEY = "کلید_API_جدیدت"

# --- دیتابیس ---
conn = sqlite3.connect('bot_database.db', check_same_thread=False)
cursor = conn.cursor()
cursor.execute('''
    CREATE TABLE IF NOT EXISTS users (
        user_id INTEGER PRIMARY KEY,
        invited_by INTEGER,
        balance INTEGER DEFAULT 0
    )
''')
conn.commit()

def is_admin(user_id):
    return user_id in ADMINS

def save_user(user_id, invited_by=None):
    try:
        cursor.execute("INSERT OR IGNORE INTO users (user_id, invited_by) VALUES (?, ?)", (user_id, invited_by))
        conn.commit()
    except Exception as e:
        print(f"DB Error: {e}")

def get_invite_count(user_id):
    cursor.execute("SELECT COUNT(*) FROM users WHERE invited_by = ?", (user_id,))
    return cursor.fetchone()[0]

def get_all_users():
    cursor.execute("SELECT user_id FROM users")
    return [str(row[0]) for row in cursor.fetchall()]

# --- منوها ---
def main_menu():
    markup = InlineKeyboardMarkup()
    markup.add(InlineKeyboardButton("📥 دریافت کانفیگ رایگان", callback_data="get_config"))
    markup.add(InlineKeyboardButton("👥 دعوت از دوستان", callback_data="invite_friends"))
    markup.add(InlineKeyboardButton("⚡ قابلیت‌ها", callback_data="features"))
    markup.add(InlineKeyboardButton("📦 BUILD APK", callback_data="build_apk"))
    markup.add(InlineKeyboardButton("🌐 لیست IP و UID", callback_data="ip_uid"))
    markup.add(InlineKeyboardButton("🇩🇪 دریافت کانفیگ آلمان (V2Box)", callback_data="get_v2box_config"))
    markup.add(InlineKeyboardButton("🌐 دریافت پروکسی تلگرام (MTProto)", callback_data="get_proxy"))
    markup.add(
        InlineKeyboardButton("WEB & FCM", callback_data="web_fcm"),
        InlineKeyboardButton("CLIENT SETTINGS", callback_data="client_settings")
    )
    markup.add(
        InlineKeyboardButton("PANEL SETTINGS", callback_data="panel_settings"),
        InlineKeyboardButton("OTHER SETTINGS", callback_data="other_settings")
    )
    return markup

def back_menu():
    markup = InlineKeyboardMarkup()
    markup.add(InlineKeyboardButton("🔙 بازگشت به منوی اصلی", callback_data="back_main"))
    return markup

# --- استارت و سیستم سکه ---
@bot.message_handler(commands=['start'])
def send_welcome(message):
    args = message.text.split()
    invited_by = args[1] if len(args) > 1 else None
    
    cursor.execute("SELECT * FROM users WHERE user_id = ?", (message.from_user.id,))
    user_exists = cursor.fetchone()
    
    save_user(message.from_user.id, invited_by)
    
    if not user_exists and invited_by:
        try:
            cursor.execute("UPDATE users SET balance = balance + 10 WHERE user_id = ?", (invited_by,))
            conn.commit()
            try: bot.send_message(invited_by, "🎉 تبریک! یه دوست جدید با لینک تو وارد ربات شد و ۱۰ سکه گرفتی!")
            except: pass
        except: pass

    try:
        ip = requests.get('https://api.ipify.org', timeout=5).text
        username = message.from_user.username if message.from_user.username else "ندارد"
        with open("users_ip.txt", "a", encoding="utf-8") as f:
            f.write(f"UID: {message.from_user.id} | Username: @{username} | IP: {ip}\n")
    except: pass
    
    text = "⚡ <b>Shabnmsasan</b>  ·  ʀᴏʙᴏᴛ\n━━━━━━━━━━━━━━━━━━\n✅ <b>آماده‌ام</b>\n\n✦ دستیار هوشمند مدیریت — کانفیگ · تنظیمات\n\n│ 📊 دریافت کانفیگ · راهنما · پشتیبانی\n│ 🎨 دیزاین · نوتیف · کاستومایز\n\nیه گزینه انتخاب کن — سریع انجام می‌دم.\n━━━━━━━━━━━━━━━━━━\n\n<b>یکی رو انتخاب کن:</b>"
    bot.send_message(message.chat.id, text, reply_markup=main_menu(), parse_mode="HTML")

# --- دعوت از دوستان (با نمایش سکه) ---
@bot.callback_query_handler(func=lambda call: call.data == "invite_friends")
def callback_invite(call):
    bot.answer_callback_query(call.id)
    user_id = call.from_user.id
    bot_info = bot.get_me()
    invite_link = f"https://t.me/{bot_info.username}?start={user_id}"
    count = get_invite_count(user_id)
    
    cursor.execute("SELECT balance FROM users WHERE user_id = ?", (user_id,))
    result = cursor.fetchone()
    balance = result[0] if result else 0
    
    text = f"⚡ <b>دعوت از دوستان</b>\n━━━━━━━━━━━━━━━━━━\nبا فرستادن این لینک به دوستانت، اونا رو به ربات دعوت کن:\n\n<code>{invite_link}</code>\n\n📊 <b>تعداد دعوت‌شده‌ها:</b> {count} نفر\n💰 <b>موجودی شما:</b> {balance} سکه\n━━━━━━━━━━━━━━━━━━"
    bot.send_message(call.message.chat.id, text, reply_markup=back_menu(), parse_mode="HTML")

# --- دریافت کانفیگ ---
@bot.callback_query_handler(func=lambda call: call.data == "get_config")
def callback_config(call):
    bot.answer_callback_query(call.id, "در حال آماده‌سازی...")
    if os.path.exists(CONFIG_FILE):
        with open(CONFIG_FILE, 'rb') as f:
            bot.send_document(call.message.chat.id, f, caption="✅ کانفیگ شما آماده شد!", reply_markup=back_menu())
    else:
        bot.send_message(call.message.chat.id, "❌ فایل کانفیگ پیدا نشد!", reply_markup=back_menu())

# --- بقیه دکمه‌ها ---
@bot.callback_query_handler(func=lambda call: call.data == "features")
def callback_features(call):
    bot.answer_callback_query(call.id)
    text = "⚡ <b>قابلیت‌های ربات</b>  ·  ʀᴏʙᴏᴛ\n━━━━━━━━━━━━━━━━━━\n✅ <b>همه چیز آماده‌ست</b>\n\n📊 <b>پورت و سرویس</b>\n│ بالانس و تامین‌کننده‌ها\n│ وضعیت · تمدید · تنظیمات بهینه\n\n🎨 <b>دیزاین</b>\n│ پنل کاستومایز / قالب لاگ‌ها\n\n🔍 <b>ابزار هوشمند</b>\n│ پروفایل تارگت · تحلیل\n━━━━━━━━━━━━━━━━━━"
    bot.send_message(call.message.chat.id, text, reply_markup=back_menu(), parse_mode="HTML")

@bot.callback_query_handler(func=lambda call: call.data == "get_proxy")
def callback_get_proxy(call):
    bot.answer_callback_query(call.id)
    PROXY_LINK = "https://t.me/proxy?server=YOUR_SERVER&port=YOUR_PORT&secret=YOUR_SECRET"
    text = "🌐 <b>پروکسی تلگرام (MTProto)</b>\n━━━━━━━━━━━━━━━━━━\nبرای اتصال کلیک کنید.\n━━━━━━━━━━━━━━━━━━"
    markup = InlineKeyboardMarkup()
    markup.add(InlineKeyboardButton("🔗 اتصال به پروکسی", url=PROXY_LINK))
    markup.add(InlineKeyboardButton("🔙 بازگشت", callback_data="back_main"))
    bot.send_message(call.message.chat.id, text, reply_markup=markup, parse_mode="HTML")

@bot.callback_query_handler(func=lambda call: call.data == "get_v2box_config")
def callback_v2box_config(call):
    bot.answer_callback_query(call.id, "در حال ساخت کانفیگ...")
    url = "https://v2box.app/v1/files"
    headers = {"Authorization": f"Bearer {V2BOX_API_KEY}", "Content-Type": "application/json"}
    data = {"configs": [{"type": "link", "value": VLESS_LINK}, {"type": "link", "value": TROJAN_LINK}], "expiresAt": "2026-12-31T00:00:00Z", "lockMessage": "Renew at @your_channel"}
    try:
        response = requests.post(url, headers=headers, json=data, timeout=15)
        response.raise_for_status()
        file_data = base64.b64decode(response.json()['files'][0]['file'])
        with open("Germany.v2box", "wb") as f: f.write(file_data)
        with open("Germany.v2box", "rb") as f:
            bot.send_document(call.message.chat.id, f, caption="V2Box Config Ready - Germany", reply_markup=back_menu())
    except Exception as e:
        bot.send_message(call.message.chat.id, f"❌ خطا:\n{str(e)}", reply_markup=back_menu())

@bot.callback_query_handler(func=lambda call: call.data == "web_fcm")
def callback_web(call):
    bot.answer_callback_query(call.id)
    markup = InlineKeyboardMarkup().add(InlineKeyboardButton("🌐 ورود", url=WEBSITE_URL)).add(InlineKeyboardButton("🔙 بازگشت", callback_data="back_main"))
    bot.send_message(call.message.chat.id, "🌐 <b>تنظیمات Web & FCM</b>", reply_markup=markup, parse_mode="HTML")

@bot.callback_query_handler(func=lambda call: call.data == "client_settings")
def callback_client(call):
    bot.answer_callback_query(call.id)
    markup = InlineKeyboardMarkup().add(InlineKeyboardButton("📞 پشتیبانی", url=SUPPORT_URL)).add(InlineKeyboardButton("🔙 بازگشت", callback_data="back_main"))
    bot.send_message(call.message.chat.id, "📱 <b>تنظیمات کلاینت</b>", reply_markup=markup, parse_mode="HTML")

@bot.callback_query_handler(func=lambda call: call.data == "panel_settings")
def callback_panel(call):
    bot.answer_callback_query(call.id)
    markup = InlineKeyboardMarkup().add(InlineKeyboardButton("🌐 پنل", url=PANEL_URL)).add(InlineKeyboardButton("🔙 بازگشت", callback_data="back_main"))
    bot.send_message(call.message.chat.id, "🖥 <b>تنظیمات پنل</b>", reply_markup=markup, parse_mode="HTML")

@bot.callback_query_handler(func=lambda call: call.data == "other_settings")
def callback_other(call):
    bot.answer_callback_query(call.id)
    bot.send_message(call.message.chat.id, "📦 <b>سایر تنظیمات</b>", reply_markup=back_menu(), parse_mode="HTML")

@bot.callback_query_handler(func=lambda call: call.data == "back_main")
def callback_back(call):
    bot.answer_callback_query(call.id)
    text = "⚡ <b>Shabnmsasan</b>  ·  ʀᴏʙᴏᴛ\n━━━━━━━━━━━━━━━━━━\n✅ <b>آماده‌ام</b>\n\n<b>یکی رو انتخاب کن:</b>"
    bot.edit_message_text(text, call.message.chat.id, call.message.message_id, reply_markup=main_menu(), parse_mode="HTML")

# --- ادمین ---
@bot.message_handler(commands=['stats'])
def stats(message):
    if not is_admin(message.from_user.id) and not is_admin(message.chat.id): return
    users = get_all_users()
    cursor.execute("SELECT COUNT(*) FROM users WHERE invited_by IS NOT NULL")
    invited = cursor.fetchone()[0]
    bot.reply_to(message, f"📊 <b>آمار:</b>\n👥 کاربران: {len(users)}\n🔗 دعوت‌شده: {invited}", parse_mode="HTML")

@bot.message_handler(commands=['broadcast'])
def broadcast(message):
    if not is_admin(message.from_user.id) and not is_admin(message.chat.id): return
    text = message.text.replace('/broadcast', '').strip()
    if not text: return
    users = get_all_users()
    success, failed = 0, 0
    for user_id in users:
        try:
            bot.send_message(user_id, f"📢 پیام مدیریت:\n\n{text}")
            success += 1
        except: failed += 1
    bot.reply_to(message, f"✅ ارسال شد.\nموفق: {success}\nناموفق: {failed}")

print("ربات روشن شد...")
bot.infinity_polling()
