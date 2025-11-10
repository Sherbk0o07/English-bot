from telebot.types import ReplyKeyboardMarkup,KeyboardButton



def pazandachilik_keyboard():
    markup = ReplyKeyboardMarkup(
        resize_keyboard=True
    )
    markup.add(
        KeyboardButton("Text Retseptlar 🍳"),
        KeyboardButton('Video Retseptlar 🎥')
    )
    return markup

def cancel_keyboard():
    markup = ReplyKeyboardMarkup(
        resize_keyboard=True
    )
    markup.add(
        KeyboardButton('Bekor qilish ❌')
    )
    return markup


def start_keyboard_button():
    markup = ReplyKeyboardMarkup(
        resize_keyboard=True
    )
    markup.add(
        KeyboardButton('Karaoke 🎤'),
        KeyboardButton('Quiz 🧠'),
        KeyboardButton("Pazandachilik 🍳"),
    )
    markup.row(
        KeyboardButton('Krasword 📝'),
        KeyboardButton('Multfilmlar 🎬'),
    )
    markup.row(
        KeyboardButton('Qiziqarli bo\'lim 🎬')
    )
    markup.row(
        KeyboardButton('Bot ishlashi boyicha savol ❓'),
        KeyboardButton('English Podcast 🎧'),
        KeyboardButton('English Word 📚'),
    )
    return markup

def quiz_keyboard():
    markup = ReplyKeyboardMarkup(
        resize_keyboard=True
    )
    buttons = [KeyboardButton(f"{i}-test 🧠" ) for i in  range(1,21)]
    
    for i in range(0,len(buttons),2):
        markup.row(*buttons[i:i+2])
    
    markup.row(
        KeyboardButton('Bekor qilish ❌')
    )
    
    return markup

def fakt():
    markup = ReplyKeyboardMarkup()
    markup.add(
        KeyboardButton('Qiziqarli faktlar 🙂'),
        KeyboardButton('Mativation gaplar 😉')
    )
    markup.row(
        KeyboardButton('Bekor qilish ❌')
    )
    return markup