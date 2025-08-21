num = int(input("Enter a positive number: "))

if num <= 0:
    print("Please enter a positive number.")
else:
    print(f"Factors of {num} are:")
    for i in range(1, num + 1):
        if num % i == 0:
            print(i)
