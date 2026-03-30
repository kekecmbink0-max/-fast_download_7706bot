import telebot
import yt_dlp
import os

API_TOKEN = '8733467570:AAF29mWHOmEI67RbVlzHAW1-PlLda591zfk'
CHANNEL_USER = '@bbsh838'

bot = telebot.TeleBot(API_TOKEN, threaded=True)

def is_subscribed(user_id):
    try:
        status = bot.get_chat_member(CHANNEL_USER, user_id).status
        return status in ['member', 'administrator', 'creator']
    except: return True

@bot.message_handler(commands=['start'])
def welcome(message):
    bot.reply_to(message, "✅ البوت شغال! أرسل رابط تيك توك أو انستا.")

@bot.message_handler(func=lambda message: True)
def main_handler(message):
    user_id = message.from_user.id
    if not is_subscribed(user_id):
        bot.send_message(message.chat.id, "⚠️ اشترك بالقناة أولاً:\nhttps://t.me/bbsh838")
        return
    url = message.text
    if "http" in url:
        sent = bot.reply_to(message, "⏳ جاري التحميل...")
        try:
            file_name = f'v_{user_id}.mp4'
            ydl_opts = {'format': 'best', 'outtmpl': file_name, 'quiet': True}
            with yt_dlp.YoutubeDL(ydl_opts) as ydl:
                ydl.download([url])
            with open(file_name, 'rb') as video:
                bot.send_video(message.chat.id, video)
            os.remove(file_name)
            bot.delete_message(message.chat.id, sent.message_id)
        except: bot.reply_to(message, "❌ فشل التحميل")

bot.infinity_polling()
