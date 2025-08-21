N = int(input("Enter a positive integer: "))
print("Even numbers from 1 to", N, "are:")
for i in range(2, N + 1, 2):
    print(i, end=" ")
