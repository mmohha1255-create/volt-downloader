import telebot
import requests

# إعدادات البوت الخاصة بك
TOKEN = "8208045004:AAF2-ykjD3KIED2ytQjj2oN4ui66vdqd-ms"
MY_CHANNEL_ID = "moass11" 

bot = telebot.TeleBot(TOKEN)

def check_sub(user_id):
    try:
        status = bot.get_chat_member(f"@{MY_CHANNEL_ID}", user_id).status
        return status in ['member', 'administrator', 'creator']
    except:
        return False

@bot.message_handler(commands=['start'])
def welcome(message):
    msg = (f"📥 أهلاً بك في بوت تحميل فيديوهات (بدون علامة)!\n\n"
           f"عشان تستخدم البوت، اشترك في القناة أولاً:\n"
           f"🔗 https://t.me/{MY_CHANNEL_ID}\n\n"
           "بعد الاشتراك، أرسل رابط الفيديو.")
    bot.send_message(message.chat.id, msg)

@bot.message_handler(func=lambda m: True)
def handle_download(message):
    user_id = message.from_user.id
    url = message.text
    if not check_sub(user_id):
        bot.send_message(message.chat.id, f"❌ عفواً! يجب عليك الاشتراك في القناة أولاً:\n@{MY_CHANNEL_ID}")
        return
    if "tiktok.com" in url:
        bot.send_message(message.chat.id, "⏳ جاري تحميل الفيديو بدون علامة مائية...")
        try:
            res = requests.get(f"https://api.tiklydown.eu.org/api/download?url={url}").json()
            video_url = res['video']['noWatermark']
            bot.send_video(message.chat.id, video_url, caption="✅ تم التحميل بنجاح\nبواسطة: @VoltSaverBot")
        except:
            bot.send_message(message.chat.id, "⚠️ حدث خطأ، تأكد من الرابط أو جرب لاحقاً.")
    else:
        bot.send_message(message.chat.id, "⚠️ من فضلك أرسل رابط تيك توك صحيح.")

bot.infinity_polling()
