from aiogram import Router, F
from aiogram.filters import Command
from aiogram.types import Message
from config import MESSAGES
from keyboards.admin import get_admin_keyboard

router = Router()

@router.message(Command("start"))
async def cmd_start(message: Message):
    await message.answer(MESSAGES['welcome'])
    # Если сообщение пришло от администратора, показываем админ-меню
    if message.from_user.id in ADMIN_IDS:
        await message.answer(MESSAGES['admin_help'], reply_markup=get_admin_keyboard())

@router.message(Command("help"))
async def cmd_help(message: Message):
    await message.answer("Я создаю опросы для записи на футбол.")