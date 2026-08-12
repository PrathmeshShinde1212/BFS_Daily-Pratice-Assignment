#Write a program to remove duplicates from the list.

numbers=[10,20,30,40,50,10,20,30]

unique=[];


for i in numbers:
    found=False
    for num in unique:
        if num == i:
            found=True
            break
    if not found:
        unique.append(i);

print("Original list",numbers);

print('List after removing duplicate:',unique)


