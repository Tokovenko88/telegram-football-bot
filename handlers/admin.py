from aiogram import Router, F
from aiogram.types import CallbackQuery, Message
from aiogram.filters import Command
from config import MESSAGES
from keyboards.polls import get_poll_keyboard
from utils.scheduler import add_scheduler_job

router = Router()

async def send_poll(message: Message):
    await message.answer(
        MESSAGES['poll_question'], 
        reply_markup=get_poll_keyboard()
    )

@router.message(Command("create_poll"))
async def cmd_create_poll(message: Message):
    if message.from_user.id not in ADMIN_IDS:
        await message.answer("У вас нет прав для этой команды.")
        return
    await send_poll(message)

@router.callback_query(F.data.startswith("poll_"))
async def process_poll_callback(callback: CallbackQuery):
    action = callback.data.split("_")[1]
    if action == "yes":
        await callback.message.answer("✅ Вы идете! Готовьте бутсы.")
    elif action == "no":
        await callback.message.answer("❌ Жаль, может быть, в следующий раз.")
    elif action == "maybe":
        await callback.message.answer("🤔 Вы под вопросом. Дайте знать позже!")
    await callback.answer()