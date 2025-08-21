N = int(input("Enter a number: "))
N = abs(N)


if N == 0:
    count = 1
else:
    count = 0
    while N > 0:
        N //= 10   
        count += 1

print("Number of digits:", count) 