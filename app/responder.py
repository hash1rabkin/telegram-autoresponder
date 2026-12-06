from datetime import time
from app.schedule import is_time_in_range

DEFAULT_RULES = [
    {
        "name": "sleep",
        "start": time(23, 0),
        "end": time(8, 0),
        "messages": {
            "family": "Вась, я щас сплю, но если чет срочное- звони",
            "default": "Доброй ночи, с прискорбием сообщаю, что я сплю. Отвечу утром после 08:00.",
        },
    },
    {
        "name": "study",
        "start": time(9, 0),
        "end": time(16, 0),
        "messages": {
            "family": "Родной, ну я учусь, как освобожусь напишу",
            "default": "Сейчас на занятиях, отвечу в перерыве.",
        },
    },
]


def get_auto_reply(current: time, group: str = "default", rules: list = DEFAULT_RULES) -> str | None:
    """Кароч возвращает текст автоответа в случае если автоответ не нужен"""
    for rule in rules:
        if is_time_in_range(current, rule["start"], rule["end"]):
            messages = rule["messages"]
            return messages.get(group, messages["default"])
    return None


if __name__ == "__main__":
    print(get_auto_reply(time(23, 45), "family"))   # Сон, но для родных)
    print(get_auto_reply(time(11, 30), "default"))  # Пары, для неродных
    print(get_auto_reply(time(19, 0), "default"))   # Свободное времечко т.е None