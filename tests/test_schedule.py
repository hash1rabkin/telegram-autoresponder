from datetime import time
from app.schedule import is_time_in_range
from app.responder import get_auto_reply


def run_tests():
    # 1. Проверка расписания (обычный интервал, переход через полночь и границы)
    assert is_time_in_range(time(23, 30), time(23, 0), time(8, 0)) is True
    assert is_time_in_range(time(6, 0), time(23, 0), time(8, 0)) is True
    assert is_time_in_range(time(23, 0), time(23, 0), time(8, 0)) is True   # точная граница начала
    assert is_time_in_range(time(8, 0), time(23, 0), time(8, 0)) is True    # точная граница конца
    assert is_time_in_range(time(12, 0), time(23, 0), time(8, 0)) is False

    # 2. Проверка выбора автоответа по группам и времени
    assert get_auto_reply(time(23, 45), group="family") == "Вась, щас сплю, если чет срочное- звони"
    assert get_auto_reply(time(23, 45), group="unknown") == "Доброй ночи, к привеликому сожалению и прискорбию я сплю, отвечу утром после 8:00."
    assert get_auto_reply(time(19, 0), group="family") is None

    # 3. Проверка ошибочных и нестандартных ситуаций (Практика №13)
    # Ситуация 1: пустой список правил
    assert get_auto_reply(time(23, 45), rules=[]) is None

    # Ситуация 2: правило без текста default для неизвестной группы
    broken_rules = [{"start": time(10, 0), "end": time(11, 0), "messages": {"family": "Привет"}}]
    assert get_auto_reply(time(10, 30), group="stranger", rules=broken_rules) is None

    # Ситуация 3: передан некорректный тип вместо datetime.time
    try:
        is_time_in_range("23:30", time(23, 0), time(8, 0))
        assert False, "Ожидалась ошибка TypeError"
    except TypeError:
        pass

    print("Все тесты успешно пройдены!")


if __name__ == "__main__":
    run_tests()