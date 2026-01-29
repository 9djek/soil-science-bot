import telebot

# --- الإعدادات ---
TOKEN = '8519288712:AAGrjj9sb2mqxv7Pi1XxdzGG5uGE7IX9v-w'
ADMIN_ID = 804491407  # الأيدي الخاص بك

bot = telebot.TeleBot(TOKEN)

# 1. رسالة الترحيب للمستخدم
@bot.message_handler(commands=['start'])
def start_message(message):
    welcome_msg = "مرحبا بك في بوت علوم التربة والموارد المائية"
    bot.reply_to(message, welcome_msg)

# 2. استقبال الرسائل وإرسال المحتوى فقط لك
@bot.message_handler(func=lambda message: True)
def forward_messages(message):
    # إرسال نص الرسالة فقط بدون أي بيانات عن المرسل
    try:
        bot.send_message(ADMIN_ID, f"وصلت رسالة جديدة:\n\n{message.text}")
        
        # تأكيد للمرسل
        bot.reply_to(message, "تم استلام رسالتك، شكراً لك.")
    except Exception as e:
        print(f"Error: {e}")

# تشغيل البوت
print("البوت يعمل الآن... (إرسال المحتوى فقط)")
bot.infinity_polling()
