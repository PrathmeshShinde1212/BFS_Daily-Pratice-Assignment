#Write a program to find the second largest element in the list.

numbers=[10,4,78,32,70,75]

first=numbers[0]
second=numbers[0]

for num in numbers:
    if(num > first):
        second=first;
        first=num;
    elif(num > second and num !=first):
        second=num;
print("The second largest is",second);