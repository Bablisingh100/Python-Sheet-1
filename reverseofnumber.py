a = int(input("Enter a number: "))


if a < 0:
    rev = -int(str(-a)[::-1])
else:
    rev = int(str(a)[::-1])

print(f"The reverse of {a} is {rev}")



