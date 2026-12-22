from datetime import date
import sys
import inflect


def main():
    birth_date = input("Date of Birth: ")

    try:
        birth_date = date.fromisoformat(birth_date)
    except ValueError:
        sys.exit("Invalid date")

    today = date.today()

    minutes = calculate_minutes(birth_date, today)

    p = inflect.engine()
    words = p.number_to_words(minutes, andword="")

    print(words.capitalize(), "minutes")


def calculate_minutes(birth_date, today):
    difference = today - birth_date
    return difference.days * 24 * 60


if __name__ == "__main__":
    main()
