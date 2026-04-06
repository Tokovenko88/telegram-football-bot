import asyncio
import logging
from aiogram import Bot, Dispatcher
from aiogram.client.default import DefaultBotProperties
from config import BOT_TOKEN, ADMIN_IDS
from handlers import start, admin
from utils.scheduler import scheduler

logging.basicConfig(level=logging.INFO)

async def main():
    bot = Bot(token=BOT_TOKEN, default=DefaultBotProperties(parse_mode="HTML"))
    dp = Dispatcher()
    dp.include_routers(start.router, admin.router)

    # Настройка планировщика
    for chat_id in ADMIN_IDS:
        for hour, minute, day, text in SCHEDULE_CONFIG["poll_times"]:
            scheduler.add_job(
                bot.send_message,
                "cron",
                args=[chat_id, text],
                kwargs={"reply_markup": get_poll_keyboard()},
                hour=hour, minute=minute, day_of_week=day
            )
    scheduler.start()
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())