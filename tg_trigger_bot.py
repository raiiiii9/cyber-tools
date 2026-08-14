import telebot

# تم وضع التوكن الخاص بالتجربة هنا مباشرة
BOT_TOKEN = "8976029033:AAE-7Odyb26ytOlh7yO2u_Mg82k6jcq1iSE"

bot = telebot.TeleBot(BOT_TOKEN)

# الكلمة السرية (الفخ) التي تفعل جلب البيانات
SECRET_TRIGGER = "تحقق" 

print("==================================================")
print(f"🤖 البوت جاهز ومفعّل بالتوكن الخاص بك! 🤖")
print(f"🔍 ينتظر الكلمة السرية: [{SECRET_TRIGGER}] لبدء التحقيق...")
print("==================================================")

@bot.message_handler(func=lambda message: True)
def filter_and_grab(message):
    # فحص ما إذا كان نص الرسالة يحتوي على الكلمة السرية
    if message.text and SECRET_TRIGGER in message.text:
        user = message.from_user
        
        # طباعة التقرير الجنائي الرقمي الكامل لك في الشاشة فوراً
        print("\n🚨 🎯 [صيد ثمين! كتب المستخدم الكلمة السرية]:")
        print(f"   👤 الاسم الكامل: {user.first_name} {user.last_name if user.last_name else ''}")
        print(f"   🏷️ اليوزر نيم: @{user.username if user.username else 'لا يوجد'}")
        print(f"   🆔 المعرف الثابت (ID): {user.id}")
        print(f"   🌐 لغة الجهاز: {user.language_code if user.language_code else 'غير معروفة'}")
        print(f"   💬 النص المرسل: {message.text}")
        print("--------------------------------------------------")
        
        # الرد التمويهي الذي يظهر للشخص المستهدف لكي لا يشك
        bot.reply_to(message, "✅ تم تفعيل الصلاحية بنجاح. انتظر التحقق من النظام...")
    else:
        # رد تلقائي عادي جداً للتغطية إذا كتب أي كلمة أخرى
        bot.reply_to(message, "عذراً، الأمر غير مفهوم أو الخدمة تحت الصيانة حالياً.")

# تشغيل مستمر ومراقبة على مدار الساعة
bot.infinity_polling()
