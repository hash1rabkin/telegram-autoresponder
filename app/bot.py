from datetime import datetime, time
import os
from dotenv import load_dotenv
import telebot

from app.responder import get_auto_reply

load_dotenv()

BOT_TOKEN = os.getenv("BOT_TOKEN", "").strip()
if not BOT_TOKEN:
    raise RuntimeError("Не задан BOT_TOKEN в .env или переменных окружения")

raw_family_ids = os.getenv("FAMILY_IDS", "")
FAMILY_IDS: set[int] = {
    int(item.strip())
    for item in raw_family_ids.split(",")
    if item.strip().isdigit()
}

bot = telebot.TeleBot(BOT_TOKEN)


def resolve_group(user_id: int | None) -> str:
    if user_id is not None and user_id in FAMILY_IDS:
        return "family"
    return "default"


def parse_simulated_time(raw_time: str) -> time:
    parts = raw_time.strip().split(":")
    if len(parts) != 2:
        raise ValueError("Формат времени должен быть ЧЧ:ММ, например 23:30")
    hour = int(parts[0])
    minute = int(parts[1])
    return time(hour=hour, minute=minute)


@bot.message_handler(commands=["start", "help"])
def handle_start(message):
    bot.reply_to(
        message,
        "Здаров! Я автоответчик.\n"
        "Напиши любое сообщение — проверю активное расписание для текущего времени.\n"
        "Для проверки любого времени на защите используй:\n"
        "/sim ЧЧ:ММ [family|default] текст — например:\n"
        "/sim 23:30 family Здаров, ты не спишь?",
    )


@bot.message_handler(commands=["sim"])
def handle_sim(message):
    parts = message.text.split(maxsplit=3)
    if len(parts) < 3:
        bot.reply_to(message, "Пример: /sim 23:30 family Привет")
        return

    _, time_str, maybe_group = parts[:3]
    try:
        sim_time = parse_simulated_time(time_str)
    except ValueError as exc:
        bot.reply_to(message, f"Ошибка времени: {exc}")
        return

    if maybe_group.lower() in ("family", "default"):
        group = maybe_group.lower()
    else:
        group = resolve_group(message.from_user.id if message.from_user else None)

    reply = get_auto_reply(sim_time, group=group)
    if reply:
        bot.reply_to(message, f"[{sim_time.strftime('%H:%M')} | {group}] {reply}")
    else:
        bot.reply_to(message, f"[{sim_time.strftime('%H:%M')} | {group}] Вне расписания — автоответ не отправляется.")


@bot.message_handler(func=lambda m: True)
def handle_message(message):
    now_time = datetime.now().time().replace(second=0, microsecond=0)
    user_id = message.from_user.id if message.from_user else None
    group = resolve_group(user_id)

    reply = get_auto_reply(now_time, group=group)
    if reply:
        bot.reply_to(message, reply)


def main():
    print("Бот запущен. Нажмите Ctrl+C для остановки.")
    bot.infinity_polling(skip_pending=True)


if __name__ == "__main__":
    main()