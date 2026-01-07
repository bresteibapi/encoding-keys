from backend.src.ciphers.cipher import crypt
import time
import threading
import telebot
import yaml

with open("./config/key.yaml", encoding="utf-8") as file:
    BOT_TOKEN = yaml.load(file, Loader=yaml.FullLoader)["BOT_TOKEN"]

bot = telebot.TeleBot(BOT_TOKEN)

@bot.message_handler(commands=['start'])
def send_welcome(message):
    welcome_text = (
        "🔐 *Шифровальщик паролей*\n\n"
        "Привет! Я бот, который шифрует твои сообщения и автоматически удаляет их через 2.5 минуты.\n\n"
        "Просто отправь мне любой текст — и я пришлю его в зашифрованном виде.\n"
        "Исходное и зашифрованное сообщения исчезнут, чтобы сохранить твою приватность.\n\n"
    )
    bot.send_message(message.chat.id, welcome_text, parse_mode="Markdown")

@bot.message_handler(func=lambda message: True)
def send_and_delete(message):
    new_text = crypt(message)

    sent = bot.reply_to(message, new_text)
    
    print((message.from_user.username or message.from_user.first_name))
    def delete_later(chat_id, bot_msg_id, user_msg_id):
        time.sleep(150)
        try:
            bot.delete_message(chat_id, bot_msg_id)
        except:
            pass
        try:
            bot.delete_message(chat_id, user_msg_id)
        except:
            pass
    
    threading.Thread(target=delete_later, args=(sent.chat.id, sent.message_id, message.message_id)).start()
    
bot.polling()


