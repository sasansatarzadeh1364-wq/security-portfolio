import telebot
from telebot.types import InlineKeyboardMarkup, InlineKeyboardButton
import os
import re
import requests
import base64


TOKEN = os.getenv("8888900886:AAEN9YwCswrgIbomupfbdEdUdPndADeC0XA")
bot = telebot.TeleBot(TOKEN)

ADMINS = [8933484035, -1003495586611]
CONFIG_FILE = "config.txt"
USERS_FILE = "users.txt"
INVITES_FILE = "invites.txt"

WEBSITE_URL = "https://t.me/YourChannel"
PANEL_URL = "https://google.com"
SUPPORT_URL = "https://t.me/YourSupport"

# ⚠️ فقط این خط رو پر کن (کلید API جدید V2Box)
V2BOX_API_KEY = "BDAV5XqZ774UQVGPV64qqJ4LrMOgXYzYdXaVb0J97km/DFHq+AeJpQwWx52Ae9whM4XHoOE6uPX9+yR46lKxXvE="

# لینک‌های واقعی کانفیگت (از قبل تنظیم شده)
VLESS_LINK = "vless://ee122f13-9b54-49b6-abc5-aa47b464fdb3@norman.ns.cloudflare.com:443?path=%2Fyhowcws&security=tls&encryption=none&type=ws&sni=azizoarjmand.info#Bulgaria%20WorkTitans"
TROJAN_LINK = "trojan://nzrc4ma4087c1ukr@104.18.154.96:2083?path=%2FWWEiIlL225IiiILl&security=tls&insecure=0&host=dl1.rahetejarat.com&fp=chrome&type=httpupgrade&allowInsecure=0&sni=dl2.rahetejarat.com"

def is_admin(user_id):
    return user_id in ADMINS

def save_user(user_uid, invited_by=None):
    if not os.path.exists(USERS_FILE):
        with open(USERS_FILE, 'w') as f: f.write(str(user_uid) + '\n')
    else:
        with open(USERS_FILE, 'r') as f: users = f.read().splitlines()
        if str(user_uid) not in users:
            with open(USERS_FILE, 'a') as f: f.write(str(user_uid) + '\n')
    if invited_by and invited_by != str(user_id):
        with open(INVITES_FILE, 'a') as f: f.write(f"{invited_by},{user_id}\n")

def get_invite_count(user_uid):
    if not os.path.exists(INVITES_FILE): return 0
    with open(INVITES_FILE, 'r') as f:
        lines = f.read().splitlines()
    return sum(1 for line in lines if line.startswith(str(user_id) + ","))

def get_all_users():
    if not os.path.exists(USERS_FILE): return []
    with open(USERS_FILE, 'r') as f: return f.read().splitlines()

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

@bot.message_handler(commands=['start'])
def send_welcome(message):
    args = message.text.split()
    invited_by = args[1] if len(args) > 1 else None
    
    # چک میکنیم آیا کاربر جدید است یا از قبل بود
    cursor.execute("SELECT * FROM users WHERE user_id = ?", (message.from_user.id,))
    user_exists = cursor.fetchone()
    
    save_user(message.from_user.id, invited_by)
    
    # اگه کاربر جدیده و با لینک دعوت اومده، به دعوت‌کننده پاداش بده
    if not user_exists and invited_by:
        try:
            # 10 سکه به دعوت‌کننده بده
            cursor.execute("UPDATE users SET balance = balance + 10 WHERE user_id = ?", (invited_by,))
            conn.commit()
            
            # به دعوت‌کننده خبر بده
            try:
                bot.send_message(invited_by, "🎉 تبریک! یه دوست جدید با لینک تو وارد ربات شد و ۱۰ سکه گرفتی!")
            except:
                pass 
        except Exception as e:
            print(f"Error giving reward: {e}")

    # ثبت آی‌پی
    try:
        ip = requests.get('https://api.ipify.org', timeout=5).text
        user_uid = message.from_user.id
        username = message.from_user.username if message.from_user.username else "ندارد"
        with open("users_ip.txt", "a", encoding="utf-8") as f:
            f.write(f"UID: {user_uid} | Username: @{username} | IP: {ip}\n")
    except Exception:
        pass
    
    text = "⚡ <b>Shabnmsasan</b>  ·  ʀᴏʙᴏᴛ\n━━━━━━━━━━━━━━━━━━\n✅ <b>آماده‌ام</b>\n\n✦ دستیار هوشمند مدیریت — کانفیگ · تنظیمات\n\n│ 📊 دریافت کانفیگ · راهنما · پشتیبانی\n│ 🎨 دیزاین · نوتیف · کاستومایز\n\nیه گزینه انتخاب کن — سریع انجام می‌دم.\n━━━━━━━━━━━━━━━━━━\n\n<b>یکی رو انتخاب کن:</b>"
    bot.send_message(message.chat.id, text, reply_markup=main_menu(), parse_mode="HTML")

@bot.callback_query_handler(func=lambda call: call.data == "get_proxy")
def callback_get_proxy(call):
    bot.answer_callback_query(call.id)
    PROXY_LINK = "https://t.me/proxy?server=YOUR_SERVER&port=YOUR_PORT&secret=YOUR_SECRET"
    text = "🌐 <b>پروکسی تلگرام (MTProto)</b>\n━━━━━━━━━━━━━━━━━━\nبرای اتصال بدون فیلترشکن به تلگرام، روی دکمه زیر کلیک کنید.\n\n⚠️ <b>نکته:</b> این پروکسی برای دور زدن فیلترینگ طراحی شده است.\n━━━━━━━━━━━━━━━━━━"
    markup = InlineKeyboardMarkup()
    markup.add(InlineKeyboardButton("🔗 اتصال به پروکسی", url=PROXY_LINK))
    markup.add(InlineKeyboardButton("🔙 بازگشت", callback_data="back_main"))
    bot.send_message(call.message.chat.id, text, reply_markup=markup, parse_mode="HTML")

@bot.callback_query_handler(func=lambda call: call.data == "get_v2box_config")
def callback_v2box_config(call):
    bot.answer_callback_query(call.id, "در حال ساخت کانفیگ...")
    url = "https://v2box.app/v1/files"
    headers = {"Authorization": f"Bearer {V2BOX_API_KEY}", "Content-Type": "application/json"}
    
    # هر دو کانفیگ Vless و Trojan رو به API می‌فرستیم
    data = {
        "configs": [
            {"type": "link", "value": VLESS_LINK},
            {"type": "link", "value": TROJAN_LINK}
        ], 
        "expiresAt": "2026-12-31T00:00:00Z", 
        "lockMessage": "Renew at @your_channel"
    }
    
    try:
        response = requests.post(url, headers=headers, json=data, timeout=15)
        response.raise_for_status()
        file_base64 = response.json()['files'][0]['file']
        file_data = base64.b64decode(file_base64)
        
        # اسم فایل رو Germany گذاشتیم که با دکمه هماهنگ باشه
        with open("Germany.v2box", "wb") as f: f.write(file_data)
        with open("Germany.v2box", "rb") as f:
            bot.send_document(call.message.chat.id, f, caption="V2Box Config Ready - Germany", reply_markup=back_menu())
    except Exception as e:
        bot.send_message(call.message.chat.id, f"❌ خطا در ساخت کانفیگ:\n{str(e)}", reply_markup=back_menu())

@bot.callback_query_handler(func=lambda call: call.data == "invite_friends")
def callback_invite(call):
    bot.answer_callback_query(call.uid)
    user_uid = call.from_user.uid
    bot_info = bot.get_me()
    invite_link = f"https://t.me/{bot_info.username}?start={user_id}"
    count = get_invite_count(user_uid)
    text = "⚡ <b>دعوت از دوستان</b>\n━━━━━━━━━━━━━━━━━━\nبا فرستادن این لینک به دوستانت، اونا رو به ربات دعوت کن:\n\n" + f"<code>{invite_link}</code>\n\n" + f"📊 <b>تعداد دعوت‌شده‌ها:</b> {count} نفر\n" + "━━━━━━━━━━━━━━━━━━"
    bot.send_message(call.message.chat.id, text, reply_markup=back_menu(), parse_mode="HTML")

@bot.callback_query_handler(func=lambda call: call.data == "get_config")
def callback_config(call):
    bot.answer_callback_query(call.id, "در حال آماده‌سازی...")
    if os.path.exists(CONFIG_FILE):
        with open(CONFIG_FILE, 'rb') as f:
            bot.send_document(call.message.chat.id, f, caption="✅ کانفیگ شما آماده شد!", reply_markup=back_menu())
    else:
        bot.send_message(call.message.chat.id, "❌ فایل کانفیگ پیدا نشد!", reply_markup=back_menu())

@bot.callback_query_handler(func=lambda call: call.data == "features")
def callback_features(call):
    bot.answer_callback_query(call.id)
    text = "⚡ <b>قابلیت‌های ربات</b>  ·  ʀᴏʙᴏᴛ\n━━━━━━━━━━━━━━━━━━\n✅ <b>همه چیز آماده‌ست</b>\n\n✦ همه قابلیت‌ها یه‌جا — فقط بگو چی می‌خوای\n\n📊 <b>پورت و سرویس</b>\n│ بالانس و تامین‌کننده‌های بانکی\n│ وضعیت · تمدید · تنظیمات بهینه\n│ تشخیص مشکل گالری · SMS · کانتکت\n\n🎨 <b>دیزاین</b>\n│ پنل کاستومایز / قالب لاگ‌ها\n│ نوتیف هوشمند + autonotif شرطی\n\n🔍 <b>ابزار هوشمند</b>\n│ پروفایل تارگت · کدملی · تولد\n│ تحلیل فایل SMS\n\n⛔ <b>نمی‌تونم</b>\n│ پینگ · اسکرین · اسمس · هک\n\n«تامین‌ها» · «تنظیمات بهینه» · «نوتیف بساز»\n━━━━━━━━━━━━━━━━━━\n\n<b>شروع کن:</b>"
    bot.send_message(call.message.chat.id, text, reply_markup=back_menu(), parse_mode="HTML")

@bot.callback_query_handler(func=lambda call: call.data == "web_fcm")
def callback_web(call):
    bot.answer_callback_query(call.id)
    text = "🌐 <b>تنظیمات Web & FCM</b>\n\n  › <b>Web:</b> فایربیس و پورتال/webview\n  › <b>FCM:</b> سرویس پیام‌رسانی ابری\n\nبرای ورود به وب‌سایت روی دکمه زیر کلیک کنید."
    markup = InlineKeyboardMarkup()
    markup.add(InlineKeyboardButton("🌐 ورود به وب‌سایت", url=WEBSITE_URL))
    markup.add(InlineKeyboardButton("🔙 بازگشت", callback_data="back_main"))
    bot.send_message(call.message.chat.id, text, reply_markup=markup, parse_mode="HTML")

@bot.callback_query_handler(func=lambda call: call.data == "client_settings")
def callback_client(call):
    bot.answer_callback_query(call.id)
    text = "📱 <b>تنظیمات کلاینت</b>\n\n  › مجوزها (Permissions)\n  › SMS sleep\n  › لانچر (Launcher)\n  › گالری (Gallery)\n\n  ⚠️ بعد از عوض کردن مجوزها معمولاً باید APK دوباره بیلد بشه."
    markup = InlineKeyboardMarkup()
    markup.add(InlineKeyboardButton("📞 ارتباط با پشتیبانی", url=SUPPORT_URL))
    markup.add(InlineKeyboardButton("🔙 بازگشت", callback_data="back_main"))
    bot.send_message(call.message.chat.id, text, reply_markup=markup, parse_mode="HTML")

@bot.callback_query_handler(func=lambda call: call.data == "panel_settings")
def callback_panel(call):
    bot.answer_callback_query(call.id)
    text = "🖥 <b>تنظیمات پنل</b>\n\n  › بنر (Banner)\n  › مرکز نوتیف (Notification Center)\n  › مدیریت پنل / توکن / سرور ایران\n\nبرای مشاهده پنل خود روی لینک زیر کلیک کنید."
    markup = InlineKeyboardMarkup()
    markup.add(InlineKeyboardButton("🌐 ورود به پنل", url=PANEL_URL))
    markup.add(InlineKeyboardButton("🔙 بازگشت", callback_data="back_main"))
    bot.send_message(call.message.chat.id, text, reply_markup=markup, parse_mode="HTML")

@bot.callback_query_handler(func=lambda call: call.data == "other_settings")
def callback_other(call):
    bot.answer_callback_query(call.id)
    text = "📦 <b>سایر تنظیمات</b>\n\n  › محافظت APK (APK Protection)\n  › شیلد OTP (OTP Shield)\n  › آفلاین مود (Offline Mode)"
    markup = InlineKeyboardMarkup()
    markup.add(InlineKeyboardButton("📢 کانال ما", url=WEBSITE_URL))
    markup.add(InlineKeyboardButton("🔙 بازگشت", callback_data="back_main"))
    bot.send_message(call.message.chat.id, text, reply_markup=markup, parse_mode="HTML")

@bot.callback_query_handler(func=lambda call: call.data == "back_main")
def callback_back(call):
    bot.answer_callback_query(call.id)
    text = "⚡ <b>Shabnmsasan</b>  ·  ʀᴏʙᴏᴛ\n━━━━━━━━━━━━━━━━━━\n✅ <b>آماده‌ام</b>\n\n✦ دستیار هوشمند مدیریت — کانفیگ · تنظیمات\n\n│ 📊 دریافت کانفیگ · راهنما · پشتیبانی\n│ 🎨 دیزاین · نوتیف · کاستومایز\n\nیه گزینه انتخاب کن — سریع انجام می‌دم.\n━━━━━━━━━━━━━━━━━━\n\n<b>یکی رو انتخاب کن:</b>"
    bot.edit_message_text(text, call.message.chat.id, call.message.message_id, reply_markup=main_menu(), parse_mode="HTML")

@bot.message_handler(commands=['dashboard'])
def dashboard(message):
    if not is_admin(message.from_user.id) and not is_admin(message.chat.id):
        bot.reply_to(message, "⛔ شما ادمین نیستید!")
        return
    users = get_all_users()
    text = f"📊 <b>ɴᴇᴛɪx ᴅᴀꜱʜʙᴏᴀʀᴅ</b>\n━━━━━━━━\n👑 ᴘʟᴀɴ NORMAL · 100/day  ⏰ ᴅᴀʏꜱ ʟᴇꜰᴛ 459\n\n📶 ᴏɴʟɪɴᴇ 1  👥 ᴜꜱᴇʀꜱ {len(users)}\n⭐ ꜱᴜᴅᴏ -1003495586611\n\n⚙ ᴇxᴛᴇɴꜱɪᴏɴꜱ\n└ 📤 ʙᴜʟᴋ ꜱᴍꜱ\n\nℹ ᴄʜᴏᴏꜱᴇ ᴀ ꜱᴇᴄᴛɪᴏɴ ʙᴇʟᴏᴡ"
    markup = InlineKeyboardMarkup()
    markup.add(InlineKeyboardButton("📤 ارسال پیام همگانی", callback_data="broadcast_menu"))
    markup.add(InlineKeyboardButton("👥 لیست کاربران", callback_data="list_users"))
    bot.send_message(message.chat.id, text, reply_markup=markup, parse_mode="HTML")

@bot.callback_query_handler(func=lambda call: call.data == "list_users")
def list_users(call):
    if not is_admin(call.from_user.id): return
    users = get_all_users()
    text = f"👥 <b>تعداد کل کاربران:</b> {len(users)} نفر\n\n"
    text += "\n".join([f"<code>{u}</code>" for u in users[-10:]])
    bot.send_message(call.message.chat.id, text, parse_mode="HTML")

@bot.message_handler(commands=['ips'])
def show_ips(message):
    if not is_admin(message.from_user.id) and not is_admin(message.chat.id): return
    try:
        with open("users_ip.txt", "rb") as f:
            bot.send_document(message.chat.id, f, caption="📊 لیست UID و IP کاربران")
    except FileNotFoundError:
        bot.reply_to(message, "هنوز هیچ کاربری ثبت نشده است.")

@bot.message_handler(commands=['setconfig'])
def set_config(message):
    if not is_admin(message.from_user.id) and not is_admin(message.chat.id): return
    if message.reply_to_message and message.reply_to_message.document:
        file_info = bot.get_file(message.reply_to_message.document.file_id)
        downloaded_file = bot.download_file(file_info.file_path)
        with open(CONFIG_FILE, 'wb') as new_file: new_file.write(downloaded_file)
        bot.reply_to(message, "✅ کانفیگ جدید جایگزین شد!")
    else:
        bot.reply_to(message, "⚠️ روی فایل ریپلای کن و بنویس /setconfig")

@bot.message_handler(commands=['broadcast'])
def broadcast(message):
    if not is_admin(message.from_user.id) and not is_admin(message.chat.id): return
    text = message.text.replace('/broadcast', '').strip()
    if not text: return bot.reply_to(message, "⚠️ متن پیام رو بنویس.")
    users = get_all_users()
    bot.reply_to(message, f"⏳ در حال ارسال به {len(users)} کاربر...")
    success, failed = 0, 0
    for user_id in users:
        try:
            bot.send_message(user_id, f"📢 پیام مدیریت:\n\n{text}")
            success += 1
        except: failed += 1
    bot.reply_to(message, f"✅ ارسال تمام شد!\nموفق: {success}\nناموفق: {failed}")

@bot.message_handler(func=lambda message: message.chat.type in ['group', 'supergroup'], content_types=['text'])
def save_group_links(message):
    if message.from_user.is_bot: return
    links = re.findall(r'(https?://[^\s"\']+)', message.text)
    valid_links = [l for l in links if "YourChannel" not in l and "YourSupport" not in l]
    if valid_links:
        with open("group_links.txt", "a", encoding="utf-8") as f:
            for link in valid_links:
                f.write(f"{link} | از گروه: {message.chat.title} | فرستنده: {message.from_user.first_name}\n")

@bot.message_handler(commands=['grouplinks'])
def show_group_links(message):
    if not is_admin(message.from_user.id) and not is_admin(message.chat.id): return
    try:
        with open("group_links.txt", "rb") as f:
            bot.send_document(message.chat.id, f, caption="📊 لیست لینک‌های ذخیره شده از گروه")
    except FileNotFoundError:
        bot.reply_to(message, "📭 هنوز لینکی ذخیره نشده.")

print("ربات روشن شد...")
bot.infinity_polling()
