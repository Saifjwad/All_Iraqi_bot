import telebot

TOKEN = "8375641783:AAFVioZ12_D9ZyhCGSAoAZpw-u77cJN_Qf8"

bot = telebot.TeleBot(TOKEN)

@bot.message_handler(commands=['start'])
def start(msg):
    bot.send_message(msg.chat.id, "👋 مرحبًا بك! تم تشغيل البوت بنجاح.")

print("Bot is running...")
bot.polling()