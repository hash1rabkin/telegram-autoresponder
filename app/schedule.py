from datetime import time


def is_time_in_range(current: time, start: time, end: time) -> bool:
    """Проверяет, находится ли время current в интервале [start, end].
    Поддерживает как обычные интервалы внутри дня (09:00 - 18:00),
    так и интервалы с переходом через полночь (22:00 - 08:00).
    """
    if start <= end:
        return start <= current <= end
    return current >= start or current <= end


if __name__ == "__main__":
    print(is_time_in_range(time(23, 30), time(22, 0), time(8, 0)))  # True
    print(is_time_in_range(time(12, 0), time(22, 0), time(8, 0)))   # False