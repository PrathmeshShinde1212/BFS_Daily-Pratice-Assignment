#Write a program to check if given number is Armstrong or not using recursive function.
def count_digits(n):
    if n == 0:
        return 0
    return 1 + count_digits(n // 10)


def armstrong_sum(n, digits):
    if n == 0:
        return 0

    digit = n % 10
    return digit ** digits + armstrong_sum(n // 10, digits)


num = int(input("Enter a number: "))

digits = count_digits(num)
total = armstrong_sum(num, digits)

if total == num:
    print("Armstrong Number")
else:
    print("Not an Armstrong Number")