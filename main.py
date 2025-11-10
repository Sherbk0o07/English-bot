from config.bot import bot
import handlers


if __name__=="__main__":
    print("Bot ishga tushdi...")
    bot.infinity_polling(timeout=65,long_polling_timeout=60) 

