# Enter number of students from user. For those many students, accept marks of 5 subjects
# from the user, calculate the percentage, and display each student's percentage and the
# average percentage of all students.

num_of_students = int(input("Enter the number of students: "))

total_percentage = 0

for student in range(1, num_of_students + 1):
    print(f"\nStudent {student}")
    sub1 = int(input("Enter marks for subject 1: "))
    sub2 = int(input("Enter marks for subject 2: "))
    sub3 = int(input("Enter marks for subject 3: "))
    sub4 = int(input("Enter marks for subject 4: "))
    sub5 = int(input("Enter marks for subject 5: "))

    total_marks = sub1 + sub2 + sub3 + sub4 + sub5
    percentage = (total_marks / 500) * 100
    total_percentage += percentage

    print(f"Percentage of Student {student}: {percentage:.2f}%")

average_percentage = total_percentage / num_of_students
print(f"\nAverage percentage of all students: {average_percentage:.2f}%")
