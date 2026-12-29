months = [
    "January", "February", "March", "April", "May", "June",
    "July", "August", "September", "October", "November", "December"
]

while True:
    date = input("Date: ").strip()

    try:
        # Format 1: MM/DD/YYYY (e.g., 9/8/1636)
        if "/" in date:
            month, day, year = date.split("/")
            month = int(month)
            day = int(day)
            year = int(year)

        # Format 2: Month DD, YYYY (e.g., September 8, 1636)
        elif "," in date:
            month_day, year = date.split(",")
            month_name, day = month_day.split()
            month = months.index(month_name.title()) + 1
            day = int(day)
            year = int(year)

        else:
            continue

        # Validate month and day ranges
        if 1 <= month <= 12 and 1 <= day <= 31:
            break

    except (ValueError, IndexError):
        continue

print(f"{year:04}-{month:02}-{day:02}")