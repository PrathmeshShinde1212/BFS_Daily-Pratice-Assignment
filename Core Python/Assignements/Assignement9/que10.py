#Write a program to reverse a number using recursion.

rev = 0


def reverse_number(n):
    global rev

    if n == 0:
        return

    digit = n % 10
    rev = rev * 10 + digit

    reverse_number(n // 10)


num = int(input("Enter a number: "))

reverse_number(num)

print("Reverse =", rev)