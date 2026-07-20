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
    try:
        date = input("Date: ").strip()

        if "/" in date:
            month, day, year = date.split("/")

            month = int(month)
            day = int(day)
            year = int(year)

        else:
            month, rest = date.split(" ", 1)
            day, year = rest.split(" ")

            if "," not in day:
                raise ValueError

            day = day.replace(",", "")

            month = months.index(month) + 1
            day = int(day)
            year = int(year)

        if month < 1 or month > 12:
            raise ValueError

        if day < 1 or day > 31:
            raise ValueError

        print(f"{year:04}-{month:02}-{day:02}")
        break

    except ValueError:
        continue