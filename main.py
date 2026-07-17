import os
import utils
import telebot
from dotenv import load_dotenv

load_dotenv()

TOKEN = os.getenv("TOKEN")

if TOKEN is None:
    print("❌ ПОМИЛКА: Токен не знадено у файлі .env!")
    print("Перевірте, чи файл називається"
          "саме '.env' і лежить поруч із main.py")
    exit()

bot = telebot.TeleBot(TOKEN)


@bot.message_handler(commands=["start", "help"])
def send_welcome(message):
    help_text = (
        "Привіт! Я Tabby-AI або просто TaBot 🤖\n\n"
        "Ось список моїх речей які я зможу зробити:\n"
        "— підкинути монетку 🪙\n"
        "— згенерувати пароль 🔑\n"
        "— отримати побажання ✨\n"
        "— розповісти жарт 🔔\n"
        "— цікавий факт 💡\n"
        "— мотиваційна цитата 📜\n"
        "— передбачення майбутнього 🔮\n"
        "— зробити комплімент 💖\n"
        "— челендж дня 🎯"
    )
    bot.send_message(message.chat.id, help_text)


@bot.message_handler(commands=["coin"])
def send_coin(message):
    a = utils.flip_coin()
    bot.send_message(message.chat.id, f"випала сторона {a}")


@bot.message_handler(commands=["password"])
def send_password(message):
    password = utils.generate_password()
    bot.send_message(
        message.chat.id, f"Новий пароль: `{password}`", parse_mode="Markdown"
    )


@bot.message_handler(commands=["wish"])
def send_wish(message):
    wish123 = utils.generate_wish()
    bot.send_message(message.chat.id, f"Побажання: {wish123}")


@bot.message_handler(commands=["joke"])
def send_joke(message):
    joke = utils.generate_joke()
    bot.send_message(message.chat.id, f"Жарт: {joke}")


@bot.message_handler(commands=["fact"])
def send_fact(message):
    fact = utils.generate_fact()
    bot.send_message(message.chat.id, f"факт: {fact}")


@bot.message_handler(commands=["quote"])
def send_quote(message):
    quote = utils.generate_quote()
    bot.send_message(message.chat.id, f"Цитата: {quote}")


@bot.message_handler(commands=["predict"])
def send_future(message):
    future = utils.predict_future()
    bot.send_message(message.chat.id, f"Твоє майбутнє: {future}")


@bot.message_handler(commands=["compliment"])
def send_comp(message):
    compliment = utils.generate_compliment()
    bot.send_message(message.chat.id, f"Комплімент: {compliment}")


@bot.message_handler(commands=["challenge"])
def send_challenge(message):
    challenge = utils.daily_challenge()
    bot.send_message(message.chat.id, f"Челлендж: {challenge}")


if __name__ == "__main__":
    print("✅ Бот успішно запущений і чекає на команди...")
    bot.infinity_polling()