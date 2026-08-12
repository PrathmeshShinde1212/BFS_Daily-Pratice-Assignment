#Write a program of having n number of elements in the list and find out even and odd elements in that list and then create two separate lists which will have even elements and other will have odd elements.

numbers=[13,80,14,27,77,19]

even=[];

odd=[];

for num in numbers:
    if(num % 2 == 0):
        even.append(num);
    else:
        odd.append(num);

print('even',even);

print('odd',odd); 