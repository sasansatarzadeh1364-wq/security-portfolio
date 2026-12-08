import socket
import sys
from datetime import datetime

# آدرس IP هدف (خود گوشی)
target = "127.0.0.1"

# چاپ زمان شروع
print("-" * 50)
print(f"در حال اسکن هدف: {target}")
print(f"زمان شروع: {str(datetime.now())}")
print("-" * 50)

try:
    # حل کردن آدرس IP (برای اطمینان)
    target_ip = socket.gethostbyname(target)
    
    # اسکن پورت‌های 1 تا 1000
    for port in range(1, 10000):
        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        s.settimeout(0.1) # زمان انتظار کوتاه برای سرعت بالا
        result = s.connect_ex((target_ip, port))
        
        if result == 0:
            print(f"✅ پورت {port} باز است")
        s.close()

except KeyboardInterrupt:
    print("\nاسکن متوقف شد توسط کاربر.")
    sys.exit()
except socket.gaierror:
    print("\nخطا: آدرس میزبان نامعتبر است.")
    sys.exit()
except socket.error:
    print("\nخطا: سرور پاسخ نمی‌دهد.")
    sys.exit()

print("-" * 50)
print(f"زمان پایان: {str(datetime.now())}")
