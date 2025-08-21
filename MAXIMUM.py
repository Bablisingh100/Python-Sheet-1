a = int(input("enter the number1:"))
b = int(input("enter the number2:"))
c = int(input("enter the number3:"))

if a >= b and a >= c:
    print("Maximum:", a)
elif b >= a and b >= c:
    print("Maximum:", b)
else:
    print("Maximum:", c)
