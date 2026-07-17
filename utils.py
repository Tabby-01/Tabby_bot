import random
import string

def flip_coin():
    a = random.choice(['Орел', 'Решка'])
    return a

def generate_password():
    characters = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789"
    password = ''.join(random.choice(characters) for _ in range(8))
    return password

def generate_wish():
    wishes = ["Гарного дня!", "Успіхів у навчанні!", "Нехай сьогодні все вдається!", "Чудового настрою!"]
    wish123 = random.choice(wishes)
    return wish123

def generate_joke():
    jokes = [
        "дальтоники не красят яйца на пасху, они подписывают какого они цвета",
        "колобок повесился",
        "— Я одразу сказала тату-майстру, що я худа за своєю природою, мінлива за своєю природою,\n "
        "тому мені потрібно щось особливе. Ми кілька годин перебирали варіанти, обговорювали нюанси, сперечалися..."
        "\n— Що в цьому він тобі набив? \n— Морду!"
    ]
    joke = random.choice(jokes)
    return joke

def generate_fact():
    facts = [
        "Єдина частина тіла, яка не має кровопостачання, \n — рогівниця очей. Кислород вона отримує безпосередньо з повітря.",
        "Ємкість міску людини перевищує 4 терабайта.",
        "Серце людини перекачує 182 мільйони літрів крові за своє життя."
    ]
    fact = random.choice(facts)
    return fact

def generate_quote():
    quotes = [
        "Зроби перший крок, і ти побачиш, що не все так страшно.",
        "Успіх — це сума маленьких зусиль, що повторюються день у день.",
        "Твоя єдина межа — це твоя уява.",
        "Великі справи починаються з маленьких рішень."
    ]
    quote = random.choice(quotes)
    return quote

def predict_future():
    predictions = [
        "Сьогодні буде вдалий день.",
        "На тебе чекає приємний сюрприз.",
        "Скоро дізнаєшся цікаву новину.",
        "Сьогодні ідеальний момент, щоб почати щось нове."
    ]
    future = random.choice(predictions)
    return future

def generate_compliment():
    compliments = [
        "Ти чудово справляєшся з програмуванням!",
        "Твоя наполегливість надихає.",
        "У тебе прекрасне почуття гумору!",
        "Ти вмієш знаходити круті рішення для складних задач."
    ]
    compliment = random.choice(compliments)
    return compliment

def daily_challenge():
    challenges = [
        "Прочитай 10 сторінок книги.",
        "Зроби 20 присідань.",
        "Вивчи 5 нових англійських слів.",
        "Напиши міні-скрипт, який автоматизує якусь твою рутину."
    ]
    challenge = random.choice(challenges)
    return challenge
