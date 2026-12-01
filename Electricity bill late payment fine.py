def calculate_late_fee(days):

    if days < 0:
        return "Invalid days"

    elif days == 0:
        return 0

    elif days <= 5:
        return days * 5

    else:
        return days * 10


days = int(input("Enter delayed days: "))

fine = calculate_late_fee(days)

if days < 0:
    print("Error: Days cannot be negative")

else:
    print("Delayed Days:", days)
    print("Total Fine: Rs.", fine)