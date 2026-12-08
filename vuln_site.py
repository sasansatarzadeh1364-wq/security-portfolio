from flask import Flask, request, render_template_string
from markupsafe import escape  # ← این خط جدید

app = Flask(__name__)

HTML_TEMPLATE = """
<!DOCTYPE html>
<html lang="fa" dir="rtl">
<head><meta charset="UTF-8"><title>پنل تست امن</title></head>
<body style="background:#1a1a2e;color:white;font-family:Tahoma;padding:20px;">
    <h1>پنل تست امنیت</h1>
    <form method="POST" action="/login">
        <input type="text" name="username" placeholder="نام کاربری"><br><br>
        <input type="password" name="password" placeholder="رمز عبور"><br><br>
        <input type="submit" value="ورود">
    </form>
    {% if user %}
        <h2>خوش آمدی {{ user }}!</h2>
    {% endif %}
</body>
</html>
"""

@app.route('/')
def home():
    return render_template_string(HTML_TEMPLATE)

@app.route('/login', methods=['POST'])
def login():
    username = request.form.get('username', '')
    # ✅ فیلتر کردن ورودی با escape (سپر امنیتی)
    safe_username = escape(username)
    return render_template_string(HTML_TEMPLATE, user=safe_username)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8081)
