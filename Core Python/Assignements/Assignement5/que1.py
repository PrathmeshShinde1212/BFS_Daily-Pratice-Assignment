# Write a program to prompt user to enter userid and password. If Id and password is incorrect give
# him chance to re-enter the credentials. Let him try 3 times. After that program terminates.

correct_id = 12
correct_password = "Prathmesh@1212"

for attempt in range(1, 4):
    print(f"Attempt {attempt} of 3")
    user_id = int(input("Enter your ID: "))
    password = input("Enter your password: ")

    if user_id == correct_id and password == correct_password:
        print("Login successful!")
        break
    else:
        print("Incorrect ID or password. Please try again.")
else:
    print("You have used all 3 attempts. Program terminated.")