import random

def get_numbers_ticket(min: int, max: int, quantity: int) -> list:
    if not (1 <= min < max <= 1000) or not (0 < quantity <= (max - min + 1)): # Перевірка вхідних параметрів
        return []

    numbers = random.sample(range(min, max + 1), quantity) # Генерація унікальних чисел

    return sorted(numbers) # Повертаємо відсортований список
