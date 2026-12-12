print("Task 1. Grade Checker")
#Taking score as input from user and printing their grade based on the score
#I've also practiced python before that's why I'm trying to do the assignment before completing the lectures:
score = int(input("Enter your score: "))
if score >= 90:
    print("Your grade is A")
elif score >= 80:
    print("Your grade is B")
elif score >= 70:
    print("Your grade is C")
elif score >= 60:
    print("Your grade is D")
else:
    print("Your grade is F")

