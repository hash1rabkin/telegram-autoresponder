from datetime import time
from app.schedule import is_time_in_range
from app.responder import get_auto_reply


def run_tests():
    # Проверка обычного интервала
    assert is_time_in_range(time(12, 0), time(9, 0), time(16, 0)) is True
    assert is_time_in_range(time(18, 0), time(9, 0), time(16, 0)) is False

    # Проверка интервала с переходом через полночь
    assert is_time_in_range(time(23, 30), time(23, 0), time(8, 0)) is True
    assert is_time_in_range(time(6, 0), time(23, 0), time(8, 0)) is True
    assert is_time_in_range(time(12, 0), time(23, 0), time(8, 0)) is False

    # Проверка выбора автоответа
    assert get_auto_reply(time(23, 45), "family") is not None
    assert get_auto_reply(time(19, 0), "default") is None

    print("Все тесты успешно пройдены!")


if __name__ == "__main__":
    run_tests()