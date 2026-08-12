# Write a program to print list after removing even numbers.

numbers=[10,27,30,87,91]

odd_numbers=[];

for i in numbers:
    if(i % 2 != 0):
        odd_numbers.append(i);
print("The original numbers:",numbers);
print("After removing even numbers",odd_numbers)