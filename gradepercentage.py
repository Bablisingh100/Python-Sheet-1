percentage = float(input("Enter percentage: "))
if percentage < 25:
    print("Grade: D")
elif 25 <= percentage < 45:
    print("Grade: C")
elif 45 <= percentage < 65:
    print("Grade: B")
elif 65 <= percentage < 85:
    print("Grade: A")
else:
    print("Grade: A+")