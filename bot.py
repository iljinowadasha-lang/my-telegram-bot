import telebot
from telebot import types

# --------------------------
# НАСТРОЙКИ
TOKEN = "8599288116:AAE2n_KfF54CTG2kJUU_mE6wb0rpFHyU514"  # <- вставь сюда токен своего бота от BotFather
ADMIN_CHAT_ID = 921083975  # <- вставь сюда свой Telegram ID
PDF_FILE_PATH = "123.pdf"      # <- файл с PDF, который положила в папку
# --------------------------

bot = telebot.TeleBot(TOKEN)

# Стартовое сообщение с кнопкой для контакта
@bot.message_handler(commands=['start'])
def start(message):
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True, one_time_keyboard=True)
    button_phone = types.KeyboardButton("Отправить номер телефона", request_contact=True)
    markup.add(button_phone)
    bot.send_message(message.chat.id,
                     "Привет! Чтобы получить гайд по написанию резюме, отправь свой номер телефона:",
                     reply_markup=markup)

# Обработка контакта
@bot.message_handler(content_types=['contact'])
def contact(message):
    if message.contact is not None:
        phone_number = message.contact.phone_number
        user_name = message.contact.first_name
        user_username = message.from_user.username  # ник в Telegram

        # Отправляем сообщение тебе в личку
        bot.send_message(
            ADMIN_CHAT_ID,
            f"Новый пользователь!\nИмя: {user_name}\nНик: @{user_username}\nТелефон: {phone_number}"
        )

        # Отправляем PDF пользователю
        with open(PDF_FILE_PATH, 'rb') as pdf:
            bot.send_document(message.chat.id, pdf)

        bot.send_message(message.chat.id, "Гайд отправлен! Спасибо 😊")


# На всё остальное
@bot.message_handler(func=lambda message: True)
def echo(message):
    bot.send_message(message.chat.id, "Нажми кнопку, чтобы отправить номер телефона")

bot.polling()

