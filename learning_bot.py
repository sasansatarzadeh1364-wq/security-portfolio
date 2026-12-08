import telebot
from telebot.types import InlineKeyboardMarkup, InlineKeyboardButton
import random

# ⚠️ توکن ربات جدیدی که ساختی رو اینجا بذار
TOKEN = "9290165597:AAE-ibL4ZHxSHOPHQBn9dCJPOqBWrFde9cw"
bot = telebot.TeleBot(TOKEN)

# --- دیتابیس سوالات ---
quiz_questions = [
    {"q": "تفاوت HTTP و HTTPS در چیست؟", "a": "HTTPS رمزنگاری شده است و از گواهی SSL استفاده می‌کند."},
    {"q": "علامت ? در کوئری دیتابیس چه کاری می‌کند؟", "a": "از حمله SQL Injection جلوگیری می‌کند (کوئری پارامتری)."},
    {"q": "پورت پیش‌فرض SSH چند است؟", "a": "پورت 22"},
    {"q": "در لینوکس چه دستوری برای دیدن پروسه‌های در حال اجرا استفاده می‌شود؟", "a": "دستور ps"},
    {"q": "آسیب‌پذیری XSS چیست؟", "a": "تزریق اسکریپت مخرب به وب‌سایت که در مرورگر کاربر اجرا می‌شود."},
    {"q": "چرا توکن ربات تلگرام نباید در کد قرار بگیرد؟", "a": "چون اگر کد لو برود، هکر می‌تواند کنترل ربات را به دست بگیرد."},
    {"q": "پورت پیش‌فرض HTTP چند است؟", "a": "پورت 80"},
    {"q": "دستور chmod 600 چه کاری می‌کند؟", "a": "فقط به صاحب فایل اجازه خواندن و نوشتن می‌دهد."}
]

current_answer = ""

# --- منوی اصلی ---
def main_menu():
    markup = InlineKeyboardMarkup()
    markup.add(InlineKeyboardButton("🎓 شروع آزمون امنیتی", callback_data="security_quiz"))
    markup.add(InlineKeyboardButton("📚 راهنمای مطالعه", callback_data="study_guide"))
    return markup

def back_menu():
    markup = InlineKeyboardMarkup()
    markup.add(InlineKeyboardButton("🔙 بازگشت به منوی اصلی", callback_data="back_main"))
    return markup

@bot.message_handler(commands=['start'])
def send_welcome(message):
    text = (
        "🎓 <b>دستیار یادگیری امنیت سایبری</b>\n"
        "━━━━━━━━━━━━━━━━━━\n"
        "سلام! من اینجام تا بهت کمک کنم مفاهیم امنیت و هک اخلاقی رو یاد بگیری.\n\n"
        "یکی از گزینه‌های زیر رو انتخاب کن:"
    )
    bot.send_message(message.chat.id, text, reply_markup=main_menu(), parse_mode="HTML")

@bot.callback_query_handler(func=lambda call: call.data == "security_quiz")
def callback_quiz(call):
    bot.answer_callback_query(call.id)
    global current_answer
    question = random.choice(quiz_questions)
    current_answer = question['a']
    
    text = (
        f"🎓 <b>سوال دانش امنیتی:</b>\n"
        f"━━━━━━━━━━━━━━━━━━\n"
        f"{question['q']}\n\n"
        f"💡 <i>برای دیدن جواب، روی دکمه زیر کلیک کن.</i>"
    )
    
    markup = InlineKeyboardMarkup()
    markup.add(InlineKeyboardButton("👁️ نمایش جواب", callback_data="show_answer"))
    markup.add(InlineKeyboardButton("🔙 بازگشت به منو", callback_data="back_main"))
    
    bot.send_message(call.message.chat.id, text, reply_markup=markup, parse_mode="HTML")

@bot.callback_query_handler(func=lambda call: call.data == "show_answer")
def callback_show_answer(call):
    bot.answer_callback_query(call.id)
    bot.send_message(call.message.chat.id, f"✅ <b>جواب:</b>\n{current_answer}", parse_mode="HTML", reply_markup=back_menu())

@bot.callback_query_handler(func=lambda call: call.data == "study_guide")
def callback_guide(call):
    bot.answer_callback_query(call.id)
    text = (
        "📚 <b>راهنمای مطالعه هکر کلاه سفید</b>\n"
        "━━━━━━━━━━━━━━━━━━\n"
        "۱. <b>لینوکس:</b> دستورات پایه مثل ls, cd, grep, ps, chmod\n"
        "۲. <b>شبکه:</b> مدل OSI، پروتکل TCP/IP، DNS\n"
        "۳. <b>پایتون:</b> socket، requests، کار با فایل\n"
        "۴. <b>وب:</b> OWASP Top 10، SQL Injection، XSS\n"
        "۵. <b>ابزارها:</b> Nmap، Burp Suite، Wireshark\n"
        "━━━━━━━━━━━━━━━━━━\n"
        "برای شروع تمرین، به سایت TryHackMe سر بزن."
    )
    bot.send_message(call.message.chat.id, text, reply_markup=back_menu(), parse_mode="HTML")

@bot.callback_query_handler(func=lambda call: call.data == "back_main")
def callback_back(call):
    bot.answer_callback_query(call.id)
    text = (
        "🎓 <b>دستیار یادگیری امنیت سایبری</b>\n"
        "━━━━━━━━━━━━━━━━━━\n"
        "سلام! من اینجام تا بهت کمک کنم مفاهیم امنیت و هک اخلاقی رو یاد بگیری.\n\n"
        "یکی از گزینه‌های زیر رو انتخاب کن:"
    )
    bot.edit_message_text(text, call.message.chat.id, call.message.message_id, reply_markup=main_menu(), parse_mode="HTML")

print("ربات آموزشی روشن شد...")
bot.infinity_polling()
