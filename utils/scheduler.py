from apscheduler.schedulers.asyncio import AsyncIOScheduler
from apscheduler.triggers.cron import CronTrigger
from config import SCHEDULE_CONFIG

scheduler = AsyncIOScheduler(timezone="Europe/Moscow")

def add_scheduler_job(bot, chat_id, hour, minute, day_of_week, text):
    scheduler.add_job(
        bot.send_message,
        CronTrigger(day_of_week=day_of_week, hour=hour, minute=minute),
        args=[chat_id, text]
    )