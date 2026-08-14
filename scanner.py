import socket

target_host = "google.com"

# قائمة بالمنافذ الشهيرة التي يركز عليها مهندسو الأمن السيبراني
# 21: FTP (نقل الملفات) | 22: SSH (الاتصال الآمن) | 443: HTTPS (تصفح آمن)
ports_to_scan = [21, 22, 80, 443]

print(f"🔍 بدء فحص المنافذ على: {target_host}\n")

for port in ports_to_scan:
    client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    client.settimeout(1.5)  # وقت الانتظار ثانية ونصف
    
    result = client.connect_ex((target_host, port))
    
    if result == 0:
        print(f"✅ [OPEN]   Port {port}")
    else:
        print(f"❌ [CLOSED] Port {port}")
        
    client.close()

print("\n✨ انتهى الفحص!")
