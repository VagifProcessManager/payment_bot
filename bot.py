import telebot

# ←←← СЮДА ВСТАВЬ СВОЙ ТОКЕН ←←←
TOKEN = '8568878571:AAFOpV4DbB5kUnbUVojYP2683rLMx62qaYc'

bot = telebot.TeleBot(TOKEN)

# Команда /start или /help
@bot.message_handler(commands=['start', 'help'])
def send_welcome(message):
    bot.reply_to(message,
        "Привет! Я бот-напоминалка по платежам.\n\n"
        "Отправь данные **в одном сообщении** через запятые:\n"
        "Фамилия Имя, Номер платежа, Сумма, Номер карты, дата оплаты\n\n"
        "Пример:\n"
        "Иванов Иван, ПЛ-2026-045, 150000, 5614 6835 1664 7120 Zafarov Abdulaziz, 01.03.2026"
    )

# Основная обработка сообщения
@bot.message_handler(func=lambda message: True)
def handle_payment(message):
    try:
        # Разделяем по запятой
        parts = [p.strip() for p in message.text.split(',')]
        
        if len(parts) != 5:
            raise ValueError
            
        full_name    = parts[0]      # Фамилия Имя
        payment_num  = parts[1]      # Номер платежа
        amount       = parts[2]      # Сумма 
        payment_card = parts[3]      # Номер карты
        payment_date = parts[4]      # Дата оплаты
        # ←←← ЗДЕСЬ МОЖЕШЬ ИЗМЕНИТЬ ТЕКСТ ОТВЕТА ←←←
        response = f"""Assalom alaykum, {full_name}!

Yaxshimisiz? Ishlaringiz yaxshimi? Charchamayapsizmi?

Sizda Bazis dasturi bo‘yicha bo‘lib-bo‘lib to‘lash jadvaliga asosan {payment_num} to‘lov sanasi yaqinlashmoqda.
Iltimos, {payment_date} sanasigacha to‘lovni amalga oshirishingizni so‘raymiz, aks holda dastur bloklanadi va to‘lov amalga oshirilmaguncha hamda blok olib tashlanmaguncha unda ishlay olmaysiz.

To‘lov summasi: {amount}

Pulni bizning kartamizga {payment_card} \n o‘tkazishingiz mumkin"""

        bot.reply_to(message, response)
        
    except:
        bot.reply_to(message,
            "❌ Неправильный формат!\n\n"
            "Отправьте строго так:\n"
            "Фамилия Имя, Номер платежа, Сумма, Номер карты\n\n"
            "Иванов Иван, ПЛ-2026-045, 150000, 5614 6835 1664 7120 Zafarov Abdulaziz, 01.03.2026"
        )

# Запуск бота
print("Бот запущен...")
bot.infinity_polling()