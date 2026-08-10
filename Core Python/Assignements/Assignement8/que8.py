def is_palindrome(n):
    original = n
    rev = 0

    while n > 0:
        digit = n % 10
        rev = rev * 10 + digit
        n = n // 10

    if original == rev:
        return True
    else:
        return False


num = int(input("Enter a number: "))

if is_palindrome(num):
    print("Palindrome")
else:
    print("Not Palindrome")