print("================================")
print("       AI STUDENT STUDY PLANNER")
print("================================")

name = input("Enter your name: ")

subjects = []

number = int(input("\nHow many subjects do you have? "))

for i in range(number):
    subject = input(f"Enter subject {i + 1}: ")
    subjects.append(subject)

hours = float(input("\nHow many hours can you study daily? "))

if number <= 0 or hours <= 0:
    print("Please enter valid values.")

else:
    time_per_subject = hours / number
    completed = 0

    print("\n========== YOUR STUDY PLAN ==========")

    for i in range(number):
        print(f"{i + 1}. {subjects[i]} - {time_per_subject:.2f} hours")

    print("\n========== TASK TRACKER ==========")

    for subject in subjects:
        answer = input(f"Have you completed {subject}? (yes/no): ")

        if answer.lower() == "yes":
            completed += 1

    progress = (completed / number) * 100

    print("\n========== YOUR PROGRESS ==========")
    print("Student:", name)
    print("Completed:", completed, "/", number)
    print("Progress:", round(progress, 2), "%")

    print("\nKeep learning and stay consistent!")
    
