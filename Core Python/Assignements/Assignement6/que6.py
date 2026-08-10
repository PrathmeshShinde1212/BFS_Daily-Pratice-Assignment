letters = 'abcdefghl'
rows = 5
for row in range(1, rows + 1):
    print('  ' * (rows - row), end='')
    count = 2 * row - 1
    for i in range(count):
        print(letters[i], end=' ')
    print()