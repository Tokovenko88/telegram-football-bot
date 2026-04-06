from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton

def get_poll_keyboard():
    keyboard = InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="✅ Пойду", callback_data="poll_yes")],
        [InlineKeyboardButton(text="❌ Не смогу", callback_data="poll_no")],
        [InlineKeyboardButton(text="🤔 Под вопросом", callback_data="poll_maybe")]
    ])
    return keyboard