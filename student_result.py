# Student Result Management System

print("===== Student Result Management System =====")

name = input("Enter student name: ")
roll_no = input("Enter roll number: ")

subject1 = int(input("Enter marks for Subject 1: "))
subject2 = int(input("Enter marks for Subject 2: "))
subject3 = int(input("Enter marks for Subject 3: "))

total = subject1 + subject2 + subject3
percentage = total / 3

print("\n----- Result -----")
print("Name:", name)
print("Roll Number:", roll_no)
print("Total Marks:", total)
print("Percentage:", percentage)

if percentage >= 40:
    print("Result: PASS")
else:
    print("Result: FAIL")
