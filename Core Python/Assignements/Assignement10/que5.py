#Accept a number from user and check if this element is present in the list or not. Also tell how many times it is present in the list.

numbers=[10,29,67,45,45]

num=int(input('Enter a number:'))
is_Present=False;
count=0

for n in numbers:
    if(n == num):
        is_Present=True
        count+=1
if is_Present:
    print(f'The number is present in the list and it is present {count} times')

else:
    print('The number is not present in the list')




