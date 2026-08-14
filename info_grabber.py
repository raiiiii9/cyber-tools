import socket
import urllib.request
import json

# ترحيب بالبرنامج
print("=== 🌐 أداة جمع معلومات المواقع 🌐 ===")
domain = input("أدخل رابط الموقع (مثال: google.com): ")

try:
    # 1. جلب رقم الآي بي (IP Address) للموقع
    ip_address = socket.gethostbyname(domain)
    print(f"\n[+] IP Address: {ip_address}")
    
    # 2. الاتصال بقاعدة بيانات جغرافية لمعرفة تفاصيل السيرفر
    url = f"https://ipapi.co{ip_address}/json/"
    req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
    
    with urllib.request.urlopen(req) as response:
        data = json.loads(response.read().decode())
        
        # 3. طباعة البيانات الأمنية والجغرافية
        print(f"[+] الدولة: {data.get('country_name', 'غير معروف')}")
        print(f"[+] المدينة: {data.get('city', 'غير معروف')}")
        print(f"[+] الشركة المستضيفة (ISP): {data.get('org', 'غير معروف')}")
        print(f"[+] خطوط الطول والعرض: {data.get('latitude')}, {data.get('longitude')}")

except Exception as e:
    print(f"\n[-] حدث خطأ أثناء جلب البيانات: {e}")

print("\n=====================================")
