print("================================")
print("       AI STUDENT STUDY PLANNER")
print("================================")

name = input("Enter your name: ")

print("\nWelcome,", name)

subjects = []

number = int(input("\nHow many subjects do you have? "))

for i in range(number):
    subject = input("Enter subject name: ")
    subjects.append(subject)

print("\n========== YOUR STUDY PLAN ==========")

for i in range(len(subjects)):
    print(f"{i + 1}. {subjects[i]} - 1 hour")

print("\nTotal study time:", number, "hours")

print("\nYour study plan is ready,", name)
print("Keep learning and stay consistent!")
