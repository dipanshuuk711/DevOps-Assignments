#Creating a dictionary where the keys are student names and the values are their grades and Grades will be on top because if I'kk keep this in while true it'll be reset.
grades = {} 
print ("Task 2. Student Grades")

while True:
# Adding a menu so the user can choose to add or update a grade, print all grades, or quit:
 print("1. Add or update a student grade")
 print("2. Print all grades")
 print("3. Quit")
 choice = input("Enter your choice (1, 2, or 3): ")

#Writing the logic
 if choice == "1":
    name = input("Student name: ")
    grade = input("Grade: ")

    if name in grades:
        grades[name] = grade
        print("Grade updated.")
    else:
        grades[name] = grade
        print("Student added.")
        print("Current grades:", grades)

 elif choice == "2":
    if grades:
        for name, grade in grades.items():
            print(name, ":", grade)
    else:
        print("No grades available.")

 elif choice == "3":
    print("Exiting program.")
    break
 else:
    print("Invalid choice. Please try again.")