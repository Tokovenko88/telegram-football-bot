from aiogram.types import ReplyKeyboardMarkup, KeyboardButton

def get_admin_keyboard():
    button = KeyboardButton(text="📋 Создать опрос")
    return ReplyKeyboardMarkup(keyboard=[[button]], resize_keyboard=True)