months = [
    "January",
    "February",
    "March",
    "April",
    "May",
    "June",
    "July",
    "August",
    "September",
    "October",
    "November",
    "December"
]

while True:
    date = input("Date: ")

    try:
        if "/" in date:
            month, day, year = date.split("/")
            month = int(month)
            day = int(day)
            year = int(year)

        else:
            month, day, year = date.split(" ")

            if not day.endswith(","):
                continue

            month = months.index(month)
            day = int(day.strip(","))
            year = int(year)

            month += 1

        if 1 <= month <= 12 and 1 <= day <= 31:
            print(f"{year}-{month:02}-{day:02}")
            break

    except (ValueError, IndexError):
        pass
