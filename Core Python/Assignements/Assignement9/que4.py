#Write a program to find sum of n numbers using recursion.

def sum_numbers(n):
    if n == 0:
        return 0

    return n + sum_numbers(n - 1)


n = int(input("Enter n: "))

print("Sum =", sum_numbers(n))