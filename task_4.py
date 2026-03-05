from datetime import datetime, timedelta


def get_upcoming_birthdays(users):

    today = datetime.today().date()
    end_date = today + timedelta(days=7)

    upcoming = []

    for user in users:

        birthday = datetime.strptime(user["birthday"], "%Y.%m.%d").date()

        birthday_this_year = birthday.replace(year=today.year)

        if birthday_this_year < today:
            birthday_this_year = birthday_this_year.replace(year=today.year + 1)

        if not (today <= birthday_this_year <= end_date):
            continue

        congratulation_date = birthday_this_year

        if congratulation_date.weekday() == 5:      # Saturday
            congratulation_date = congratulation_date + timedelta(days=2)
        elif congratulation_date.weekday() == 6:    # Sunday
            congratulation_date = congratulation_date + timedelta(days=1)

        upcoming.append({
            "name": user["name"],
            "congratulation_date": congratulation_date.strftime("%Y.%m.%d")
        })

    return upcoming


if __name__ == "__main__":
    users = [
        {"name": "John Doe", "birthday": "1985.03.07"},
        {"name": "Jane Smith", "birthday": "1990.03.09"},
    ]

    print(get_upcoming_birthdays(users))