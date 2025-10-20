from datetime import datetime, timedelta

def get_upcoming_birthdays(users: list) -> list:
    today = datetime.today().date()
    upcoming_birthdays = []

    for user in users:
        birthday = datetime.strptime(user["birthday"], "%Y.%m.%d").date() # Отримуємо дату народження як об'єкт datetime.date
        birthday_this_year = birthday.replace(year=today.year)

        if birthday_this_year < today: # Якщо день народження вже минув у цьому році — переносимо на наступний
            birthday_this_year = birthday_this_year.replace(year=today.year + 1)

        days_difference = (birthday_this_year - today).days # Різниця між днем народження і сьогодні

        if 0 <= days_difference <= 7: # Якщо день народження протягом 7 днів
            congratulation_date = birthday_this_year

            # Якщо день народження у вихідний — переносимо на понеділок
            if congratulation_date.weekday() == 5:  # субота
                congratulation_date += timedelta(days=2)
            elif congratulation_date.weekday() == 6:  # неділя
                congratulation_date += timedelta(days=1)

            upcoming_birthdays.append({
                "name": user["name"],
                "congratulation_date": congratulation_date.strftime("%Y.%m.%d")
            })

    return upcoming_birthdays
