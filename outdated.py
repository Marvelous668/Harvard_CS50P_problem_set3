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
        date = input("Date: ").title()

        if "/" in date:
            month , day , year = date.split("/")
            month = int(month)
            day = int(day)
            year = int(year)

        elif "," in date:
            part1, year = date.split(",")
            month_str, day = part1.strip().split()

            if month_str not in months:
                continue
        
            month = months.index(month_str) + 1
            day = int(day)
            year = int(year.strip())

        
        else:
            continue

        if 1 <= month <= 12 and 1 <= day <= 31 :
            print(f"{year}-{month:02d}-{day:02d}")
            break


    except ValueError:
        continue