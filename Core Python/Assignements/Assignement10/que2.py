#Write a program to find maximum and minimum element in a list.

number=[10, 20, 30, 40, 50]

max=number[0];
min=number[0];

for num in number:
    if(num > max):
        max=num
    if (num < min):
        min=num

print("Maxminum",max);
print("Minimum",min);

#with in built in function
#numbers = [10, 25, 5, 40, 15]

#print("Maximum element:", max(numbers))
#print("Minimum element:", min(numbers))