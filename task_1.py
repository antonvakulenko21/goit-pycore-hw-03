from datetime import datetime

def get_days_from(date: str) -> int:
    try:
       given_data = datetime.strptime(date,"%Y-%m-%d").date()
    except ValueError:
        print("Plz Use YYYY-MM-DD")
        return None
    today = datetime.today().date()
    difference = today - given_data

    return difference.days

print(get_days_from("2026-03-10"))