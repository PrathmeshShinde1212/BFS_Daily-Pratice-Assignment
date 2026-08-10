def sum_odd(n):
    total = 0

    for i in range(1, n + 1, 2):
        total = total + i

    return total


n = int(input("Enter n: "))

result = sum_odd(n)

print("Sum of odd numbers =", result)