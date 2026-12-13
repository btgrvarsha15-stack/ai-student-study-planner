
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

hours = float(input("\nHow many hours can you study daily? "))

if hours <= 0:
    print("Please enter a valid study time.")
else:
    time_per_subject = hours / number

    print("\n========== YOUR STUDY PLAN ==========")

    for i in range(len(subjects)):
        print(f"{subjects[i]}: {time_per_subject:.2f} hours")

    print("\nTotal daily study time:", hours, "hours")
    print("\nYour study plan is ready,", name)
    print("Keep learning and stay consistent!")
    
