a = int(input("enter the angle:"))
b = int(input("enter the angle:"))
c = int(input("enter the angle:"))

if a + b + c != 180:
    print("straight line")
elif 90 in (a, b, c):
    print("Right triangle")
elif a > 90 or b > 90 or c > 90:
    print("Obtuse triangle")
else:
    print("Acute triangle")