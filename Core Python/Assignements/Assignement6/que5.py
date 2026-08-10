rows = 5
for row in range(1, rows + 1):

    print('  ' * (rows - row), end='')
    for num in range(1, 2 * row):
        print(num, end=' ')
    print()

               