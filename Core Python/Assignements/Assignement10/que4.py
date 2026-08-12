#Write a program to reverse the list.(without using in built function)

numbers=[10,20,30,40,50]
reversed_numbers=[]
for i in range(len(numbers)-1,-1,-1):
    reversed_numbers.append(numbers[i])
print("Original list:", numbers)
print("Reversed list:", reversed_numbers)
