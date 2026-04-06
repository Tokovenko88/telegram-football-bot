import os
from dotenv import load_dotenv
from datetime import datetime

load_dotenv()

# --- Настройки бота ---
BOT_TOKEN = os.getenv("BOT_TOKEN")
ADMIN_IDS = [5056305232]  # Укажите сюда ваш Telegram ID

# --- Настройки тренировок ---
TRAININGS = {
    1: {  # Вторник (weekday 1)
        "place": "Муссон",
        "time": "20:00",
        "full_time": "Сбор в 19:45, начало в 20:00"
    },
    3: {  # Четверг (weekday 3)
        "place": "Муссон",
        "time": "20:00",
        "full_time": "Сбор в 19:45, начало в 20:00"
    },
    4: {  # Пятница (weekday 4)
        "place": "Спартак",
        "time": "20:15",
        "full_time": "Сбор в 20:00, начало в 20:15"
    }
}

# Функция для получения информации о тренировке по дню недели
def get_training_info(weekday: int):
    """Возвращает информацию о тренировке для указанного дня недели (0=Пн, 1=Вт, ..., 6=Вс)"""
    if weekday in TRAININGS:
        training = TRAININGS[weekday]
        day_name = ["Понедельник", "Вторник", "Среда", "Четверг", "Пятница", "Суббота", "Воскресенье"][weekday]
        return {
            "place": training["place"],
            "time": training["time"],
            "full_time": training["full_time"],
            "day_name": day_name
        }
    return None

# --- Настройки расписания опросов (APScheduler) ---
# Формат: (час, минута, день_недели, фраза_для_уведомления)
# 0 - Понедельник, 1 - Вторник, ... 6 - Воскресенье
SCHEDULE_CONFIG = {
    "poll_times": [
        (8, 0, 1, "Доброе утро! Сегодня"),   # Понедельник утром
        (19, 30, 2, "Напоминаю! Успеваем записаться на игру.")      # Среда вечером (перед четвергом)
        # При необходимости можно добавить больше напоминаний
    ]
}

# --- Тексты сообщений бота ---
MESSAGES = {
    'welcome': "⚽️ Привет! Я помогаю организовывать футбольные тренировки.",
    'admin_help': "Вы админ. Нажмите 'Создать опрос', чтобы начать.",
    'poll_created': "✅ Опрос создан! Игроки могут записаться ниже.",
    
    # Динамическое сообщение с днём недели будет формироваться в коде бота
    'poll_question_base': "📅 Запись на игру!\n",
    
    'auto_poll_reminder': "🔔 Автоматическое напоминание! Час до сбора."
}

# Пример формирования полного текста опроса (рекомендую использовать эту функцию в боте)
def create_poll_message(weekday: int = None):
    """Создаёт сообщение для опроса с актуальным днём недели"""
    if weekday is None:
        weekday = datetime.now().weekday()
    
    training = get_training_info(weekday)
    if not training:
        return MESSAGES['poll_question_base'] + "Тренировки в этот день нет."
    
    return (
        f"📅 Запись на игру!\n"
        f"🗓 День: {training['day_name']}\n"
        f"📍 Место: {training['place']}\n"
        f"⏰ Время: {training['full_time']}"
    )