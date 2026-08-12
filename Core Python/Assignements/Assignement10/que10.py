# Write a program to remove all occurrences of a given element in the list.

numbres=[10,90,46,11,10,56,90,46,9]
new_list=[]

num=int(input('Enter a number:'));

for n in numbres:
    if(n != num):
        new_list.append(n);

print("Original list",numbres);
print("List after removing all occurance",new_list)
