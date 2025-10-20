import re

def normalize_phone(phone_number: str) -> str:

    cleaned = re.sub(r"[^\d+]", "", phone_number.strip()) # Видаляємо всі символи, крім цифр і '+'

    if cleaned.startswith("+380"): # Якщо номер вже має формат +380..., просто повертаємо його
        return cleaned

    if cleaned.startswith("380"): # Якщо номер починається з 380, але без '+'
        return "+" + cleaned

    if cleaned.startswith("0"): # Якщо номер починається з 0 або будь-якого іншого формату без коду
        return "+38" + cleaned

    return "+38" + cleaned # Якщо номер не містить міжнародного коду і не починається з 0
