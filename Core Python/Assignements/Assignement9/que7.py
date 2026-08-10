#Write a program to find sum of digits of a number using recursion.

def sum_digits(n):
    if n == 0:
        return 0

    digit = n % 10

    return digit + sum_digits(n // 10)


num = int(input("Enter a number: "))

print("Sum of digits =", sum_digits(num))