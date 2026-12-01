def calculate_consultation_fee(age):

    if age < 0:
        return "Invalid age"

    elif age < 12:
        return 100

    elif age <= 59:
        return 200

    else:
        return 120


age = int(input("Enter patient's age: "))

fee = calculate_consultation_fee(age)

if age < 0:
    print("Error: Age cannot be negative")

else:
    print("Patient Age:", age)
    print("Consultation Fee: Rs.", fee)