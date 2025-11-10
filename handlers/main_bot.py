from config.bot import bot,keys
from telebot.types import Message
from googleapiclient.discovery import build 
import keyboards as buttons

from utils.karaoki import search_karaoke_videos
from utils.multik import search_multik_videos

import requests
from utils.fakt import random_gap,random_fakt



    
@bot.message_handler(commands=['start','help'])
def start_handler(messages:Message):
    print('ishladi')
    chat_id = messages.chat.id
    user_id = messages.from_user.id
    command  = messages.text.split()[0]
    
    if command == '/start':
        bot.send_message(
            chat_id,
            f'Asalomu alykum,{messages.from_user.first_name} ! Botga xush kelibsiz! ',
            reply_markup=buttons.start_keyboard_button()
        )
    else:
        bot.send_message(
            chat_id,
            f"Bu bot yordam berish uchun yaratilgan botdir. /start buyrug'ini bosin va tugmalardan birini tanglang!",
        )

state = {
    
}

@bot.message_handler(regexp='Karaoke 🎤')
def karaoke_handler(message:Message):
    chat_id = message.chat.id
    
    state[chat_id]='awaiting_song_name'
    
    bot.send_message(
        chat_id,
        "Karaoke bo'limiga xush kelibsiz!Bu bolimda siz ozingizga yoqan qoshiqlarni izlab karaoke qilishingiz mukin!"
    )
    bot.send_message(
        chat_id,
        "Iltimos qoshiq nomini kiriting:",
        reply_markup = buttons.cancel_keyboard()
    )
    
@bot.message_handler(func=lambda message:message.text == 'Bekor qilish ❌')
def cancel_handler(message:Message):
    chat_id = message.chat.id
    if chat_id in state:
        del state[chat_id]
    bot.send_message(
        chat_id,
        'Amal bekor qilindi.',
        reply_markup=buttons.start_keyboard_button()
    )


@bot.message_handler(func=lambda message: state.get(message.chat.id)=='awaiting_song_name')
def send_karaoke_link(message:Message):
    chat_id = message.chat.id
    song_name = message.text
    title,url = search_karaoke_videos(song_name)
    if url:
        bot.send_message(
            chat_id,
            f"Siz izlagan qoshiq topildi:\n{title}\n{url}"
        )
        del state[chat_id]
    else:
        bot.send_message(
            chat_id,
            "Kechirasiz,siz izlagan qoshiq topilmadi.",
        )
        state[chat_id]='awaiting_song_name'
        bot.send_message(
            chat_id,
            "Iltimos qoshiq nomini qaytadan kiriting:"
        )


@bot.message_handler(regexp='Multfilmlar 🎬')
def multik_handler(message:Message):
    chat_id = message.chat.id
    state[chat_id]='awaiting_cartoon_name'
    
    bot.send_message(
        chat_id,
        "Multfilmlar bolimiga xush kelibsiz! Bu bolimda siz ozingizga yoqan multfilmlarni izlab tomsha qilishingiz mumkin boladi!"      
    )
    bot.send_message(
        chat_id,
        "Iltimos multfilm nomini kiriting",
        reply_markup=buttons.cancel_keyboard()
    )

@bot.message_handler(func=lambda message:state.get(message.chat.id)=='awaiting_cartoon_name')
def send_multik_link(message:Message):
    chat_id = message.chat.id
    cartoon_name = message.text
    title,url = search_multik_videos(cartoon_name)
    if url:
        bot.send_message(
            chat_id,
            f"Siz izlagan multfilm topildi:\n{title}\n{url}"
        )
        del state[chat_id]
    else:
        bot.send_message(
            chat_id,
            "Kechirasiz,siz izlagan multfil topilmadi."
        )
        state[chat_id]='awaiting_cartoon_name'
        
        bot.send_message(
            chat_id,
            "Iltimos multfilm nomini qaytadan kiriting:"
        )

quiz_link ={
    '1-test 🧠':'aITlAYzI',
    '2-test 🧠':'yibpBmvc',
    '3-test 🧠':'fXx64Uye',
    '4-test 🧠':'zdERRYyb',
    '5-test 🧠':'prKETFEb',
    '6-test 🧠':'J6yLa1MK',
    '7-test 🧠':'Z2HZgvHv',
    '8-test 🧠':'wMia1QO2',
    '9-test 🧠':'BoCiLDc5BoCiLDc5',
    '10-test 🧠':'WTpDQzqO',
    '11-test 🧠':'a6DdFi8o',
    '12-test 🧠':'h4LKr0xO',
    '13-test 🧠':'RMlgum9Y',
    '14-test 🧠':'YEbDwRsG',
    '15-test 🧠':'6bo41OzK',
    '16-test 🧠':'I5oO7VtL',
    '17-test 🧠':'2OCnW6PE',
    '18-test 🧠':'BoCiLDc5',
    '19-test 🧠':'SE9tbN6z',
    '20-test 🧠':'wKg49BfF',
}


@bot.message_handler(regexp='Quiz 🧠')
def quiz_handler(message:Message):
    chat_id = message.chat.id
    bot.send_message(
        chat_id,
        "Quiz bolimiga xush kelibsiz! Quyidagi tugmalardan birini tanlang:",
        reply_markup=buttons.quiz_keyboard()    
    )


@bot.message_handler(func=lambda message:message.text in quiz_link)
def send_quiz_link(message:Message):
    chat_id = message.chat.id
    quiz_url = quiz_link[message.text]
    bot.send_message(
        chat_id,
        f"Siz tanlagan quiz:\nhttps://t.me/QuizBot?start={quiz_url}"
    )

@bot.message_handler(regexp='Krasword 📝')
def send_zip(message:Message):
    chat_id = message.chat.id
    zip_path = 'data/kross.zip'
    with open('data/Screenshot 2025-11-10 012709.png','rb') as photo:
        bot.send_photo(
            chat_id,
            photo,
            caption="Ishlatish qolanmasi:\nFolderni yuklab olgach uni zip holatidan chiqarib olin va folder ichiga kiring songra rasmdagi fileni ustiga 2 marta bosing "
        )
    with open(zip_path,'rb') as f:
        bot.send_document(
            chat_id,
            f
        )


@bot.message_handler(regexp='Pazandachilik 🍳')
def pazandachilik(message:Message):
    chat_id = message.chat.id
    state[chat_id]='cooking'
    
    bot.send_message(
        chat_id,
        'Assalomu alaykum! 🍳\nTaom nomini yozing va men sizga retseptini yuboraman!',
        reply_markup=buttons.cancel_keyboard()
    )
    
from urllib.parse import quote
    
@bot.message_handler(func=lambda message: state.get(message.chat.id) == 'cooking')
def cooking(message: Message):
    chat_id = message.chat.id
    meal_name = message.text.strip()

    if not meal_name:
        bot.send_message(chat_id, "Iltimos, taom nomini yozing!")
        return

    meal_name_encoded = quote(meal_name)
    url = f"https://www.themealdb.com/api/json/v1/1/search.php?s={meal_name_encoded}"

    try:
        response = requests.get(url)
        data = response.json()
    except ValueError:
        bot.send_message(chat_id, "Kechirasiz, serverdan javob kelmadi. Iltimos, keyinroq urinib ko‘ring.")
        return
    except requests.exceptions.RequestException:
        bot.send_message(chat_id, "Internetga ulanishingizni tekshiring.")
        return

    if data.get('meals'):
        meal = data['meals'][0]
        meal_title = meal['strMeal']
        meal_category = meal['strCategory']
        meal_area = meal['strArea']
        meal_instructions = meal['strInstructions']
        meal_img = meal['strMealThumb']
        meal_video = meal['strYoutube']

        # Ingredientlarni yig‘ish
        ingredients = []
        for i in range(1, 21):
            ingredient = meal.get(f'strIngredient{i}')
            measure = meal.get(f'strMeasure{i}')
            if ingredient and ingredient.strip():
                ingredients.append(f"{ingredient} - {measure}")
        ingredients_text = "\n".join(ingredients)

        # Captionni qisqartirish uchun faqat qisqacha ma'lumot
        caption_text = (
            f"🍽 Taom: {meal_title}\n"
            f"Kategoriya: {meal_category}\n"
            f"Mamlakat: {meal_area}"
        )

        # Rasmni yuborish
        bot.send_photo(chat_id, photo=meal_img, caption=caption_text)

        # Ingredientlar va tayyorlash bo‘limini alohida matn sifatida yuborish
        details_text = (
            f"🧾 Ingredientlar:\n{ingredients_text}\n\n"
            f"📖 Tayyorlash:\n{meal_instructions}\n\n"
            f"🎥 Video: {meal_video}"
        )

        # Agar matn juda uzun bo‘lsa, Telegram xatosini oldini olish uchun bo‘laklarga bo‘lish
        max_len = 4000  # Telegram xatolik bermasligi uchun xavfsiz limit
        for i in range(0, len(details_text), max_len):
            bot.send_message(chat_id, details_text[i:i+max_len])

        # Holatni o‘chirish
        del state[chat_id]

    else:
        state[chat_id] = 'cooking'
        bot.send_message(chat_id, "Kechirasiz, bunday taom topilmadi. Iltimos boshqa nom kiriting!")




@bot.message_handler(regexp='Bot ishlashi boyicha savol ❓')
def send_admin(message:Message):
    chat_id = message.chat.id
    state[chat_id] = 'admin_for_message'
    bot.send_message(
        chat_id,
        'Iltimos bot ishlashi boyicha qanday savol yoki takliflaringizni yozib qoldiring adminlar siz bilan bog\'lanishadi'
        )

@bot.message_handler(func=lambda message:state.get(message.chat.id)=='admin_for_message')
def success_message(message:Message):
    chat_id = message.chat.id
    del state[chat_id]
    admin = keys.admin_id
    bot.send_message(
        admin,
        f"Bot ishlashi boyicha Xabar bor \nBot Funy bot\nuser_id:{chat_id}\nsavol:{message.text}"
    )
    bot.send_message(
        chat_id,
        'Xabar yuborildi iltimos tez orada adminlar siz bilan bog\'lanishdi'
    )

english_words = """
```
Hello - Salom
Goodbye - Xayr
Please - Iltimos
Thank you - Rahmat
Yes - Ha
No - Yo‘q
Friend - Do‘st
Love - Sevgi
Happy - Baxtli
Sad - Xafa
Day - Kun
Night - Kecha
Morning - Ertalab
Evening - Kechqurun
Man - Erkak
Woman - Ayol
Boy - Bola (o‘g‘il)
Girl - Qiz
Father - Ota
Mother - Ona
Brother - Aka / Uka
Sister - Opa / Singil
Home - Uy
School - Maktab
Teacher - O‘qituvchi
Student - O‘quvchi
Book - Kitob
Pen - Ruchka
Table - Stol
Chair - Stul
Phone - Telefon
Computer - Kompyuter
Water - Suv
Food - Ovqat
Bread - Non
Milk - Sut
Apple - Olma
Dog - It
Cat - Mushuk
Car - Mashina
Bus - Avtobus
Road - Yo‘l
Street - Ko‘cha
Shop - Do‘kon
Money - Pul
Work - Ish
Job - Kasb
City - Shahar
Country - Mamlakat
Weather - Ob-havo
Rain - Yomg‘ir
Snow - Qor
Sun - Quyosh
Moon - Oy
Star - Yulduz
Sky - Osmon
Sea - Dengiz
River - Daryo
Mountain - Tog‘
Tree - Daraxt
Flower - Gul
Friendship - Do‘stlik
Life - Hayot
Time - Vaqt
World - Dunyo
Year - Yil
Month - Oy
Week - Hafta
Day - Kun
Hour - Soat
Minute - Daqiqa
Second - Sonya
Small - Kichik
Big - Katta
Old - Eski
New - Yangi
Hot - Issiq
Cold - Sovuq
Fast - Tez
Slow - Sekin
Good - Yaxshi
Bad - Yomon
Beautiful - Chiroyli
Ugly - Xunuk
Strong - Kuchli
Weak - Zaif
Clean - Toza
Dirty - Kir
Open - Ochiq
Close - Yopiq
Up - Yuqoriga
Down - Pastga
Right - O‘ng
Left - Chap
Inside - Ichida
Outside - Tashqarida
Before - Oldin
After - Keyin
Always - Har doim
Never - Hech qachon
Sometimes - Ba’zan
Today - Bugun
Tomorrow - Ertaga
Yesterday - Kecha
```
"""

@bot.message_handler(regexp='English Word 📚')
def send_english_words(message:Message):
    chat_id = message.chat.id
    
    bot.send_message(
        chat_id,
        english_words,
        parse_mode='Markdown'
    )
    
@bot.message_handler(func=lambda message:message.text == "Qiziqarli bo'lim 🎬")
def qaytar_soz(message:Message):
    chat_id = message.chat.id
    
    bot.send_message(
        chat_id,
        'Bolimlardan birini tanlang',
        reply_markup=buttons.fakt()
    )

Words = ['Mativation gaplar 😉','Qiziqarli faktlar 🙂']

@bot.message_handler(func=lambda message:message.text in Words)
def qaytar_sozlarni(message:Message):
    chat_id = message.chat.id
    text = message.text
    
    if text == 'Mativation gaplar 😉':
        bot.send_message(
            chat_id,
            random_gap()
        )
    else:
        bot.send_message(
            chat_id,
            random_fakt()
        )

@bot.message_handler(regexp='English Podcast 🎧')
def channel(message:Message):
    chat_id = message.chat.id
    
    bot.send_message(
        chat_id,
        "Bizning rasmiy kanal: https://t.me/digionuz",
    )