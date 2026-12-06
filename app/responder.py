from datetime import time
from app.schedule import is_time_in_range

DEFAULT_RULES = [
    {
        "name": "night_sleep",
        "start": time(23, 0),
        "end": time(8, 0),
        "messages": {
            "family": "Вась, щас сплю, если чет срочное- звони",
            "default": "Доброй ночи, к привеликому сожалению и прискорбию я сплю, отвечу утром после 8:00.",
        },
    },
    {
        "name": "lunch",
        "start": time(14, 0),
        "end": time(15, 0),
        "messages": {
            "family": "Родной, я щас хаваю, скоро освобожусь и отвечу",
            "default": "Сейчас на обеде (14:00–15:00), отвечу чуть позже.",
        },
    },
]


def get_auto_reply(
    current: time,
    group: str = "default",
    rules: list[dict] | None = None,
) -> str | None:
    """Подбирает текст автоответа по времени и группе контакта"""
    if not isinstance(current, time):
        raise TypeError("Аргумент current должен быть объектом datetime.time")

    active_rules = DEFAULT_RULES if rules is None else rules
    if not active_rules:
        return None

    normalized_group = group.strip().lower() if isinstance(group, str) and group.strip() else "default"

    for rule in active_rules:
        start = rule.get("start")
        end = rule.get("end")
        messages = rule.get("messages")

        if not isinstance(start, time) or not isinstance(end, time) or not isinstance(messages, dict):
            continue

        if is_time_in_range(current, start, end):
            return messages.get(normalized_group) or messages.get("default")

    return None


if __name__ == "__main__":
    print("Ночь (родные):", get_auto_reply(time(23, 30), group="family"))
    print("Ночь (неродные):", get_auto_reply(time(23, 30)))
    print("День (вне расписания):", get_auto_reply(time(12, 0)))