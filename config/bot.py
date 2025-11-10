from telebot import TeleBot,custom_filters
from config.settings import keys
from telebot.storage import StateMemoryStorage
from telebot.types import BotCommand



bot = TeleBot(keys.token,state_storage=StateMemoryStorage())
bot.add_custom_filter(custom_filters.StateFilter(bot))

bot.set_my_commands(
    commands = [
        BotCommand("start",description="Botni ishga tushirish"),
        BotCommand('help',description="Yordam olish")
    ]
)