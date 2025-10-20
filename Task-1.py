from datetime import datetime

def get_days_from_today(date: str) -> int:
    try:
        input_date = datetime.strptime(date, "%Y-%m-%d").date() # Перетворення рядка в об'єкт дати
        today = datetime.today().date() # Поточна дата
        difference = today - input_date # Різниця між датами
        return difference.days
    except ValueError:
        print("Неправильний формат дати! Використовуйте формат 'РРРР-ММ-ДД'.") # Якщо формат введено неправильно
        return 0
