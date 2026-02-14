day = int(input())
month = input()
year = int(input())

if day >= 1 and day <= 31:
    if month == "January" or month == "February" or month == "March" or month == "April" or month == "May" or month == "June" or month == "July" or month == "August" or month == "September" or month == "October" or month == "November" or month == "December":
        if year >= 1900 and year <= 2100:
            print(day)
            print(month)
            print(year)
