from datetime import time


def is_time_in_range(current: time, start: time, end: time) -> bool:
    """Проверяет, попадает ли время current в интервал [start, end], включая переход через полночь."""
    if not all(isinstance(t, time) for t in (current, start, end)):
        raise TypeError("Аргументы current, start и end должны быть объектами datetime.time")

    if start <= end:
        return start <= current <= end
    return current >= start or current <= end