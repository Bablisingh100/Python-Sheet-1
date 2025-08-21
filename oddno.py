N = int(input("Enter a positive integer: "))
print("Odd numbers from 1 to", N, "are:")
for i in range(1, N + 1, 2):
    print(i, end=" ")