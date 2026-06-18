# Program to print the first N terms of the Fibonacci sequence

N = int(input("Enter the value of N: "))

a, b = 0, 1

for i in range(N):
    print(a, end=" ")
    a, b = b, a + b