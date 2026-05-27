print("===== CLASS MARKS PERCENTAGE CALCULATOR =====")

# ===== CLASS DETAILS =====
class_name = input("Enter Class Name: ")
num_students = int(input("Enter number of students: "))

# ===== SUBJECTS SETUP (ONLY ONCE) =====
subjects = []
max_marks = {}

print("\nEnter subject details (ONLY ONCE for entire class):")

for sub in input("Enter subjects (comma separated): ").split(","):
    subject = sub.strip().capitalize()
    subjects.append(subject)

    while True:
        try:
            total = int(input(f"Enter maximum marks for {subject}: "))
            if total <= 0:
                print("⚠️ Must be greater than 0")
                continue
            max_marks[subject] = total
            break
        except ValueError:
            print("⚠️ Enter valid number")

# ===== STORAGE =====
class_data = []

# ===== STUDENT INPUT =====
for i in range(num_students):
    print(f"\n===== Student {i+1} =====")

    name = input("Enter student name: ")

    total_obtained = 0
    total_max = 0

    for subject in subjects:
        while True:
            try:
                obtained = int(input(f"Enter marks in {subject} (out of {max_marks[subject]}): "))

                if obtained < 0 or obtained > max_marks[subject]:
                    print(f"⚠️ Must be between 0 and {max_marks[subject]}")
                    continue

                total_obtained += obtained
                total_max += max_marks[subject]
                break

            except ValueError:
                print("⚠️ Enter numbers only!")

    # ===== CALCULATION =====
    percentage = (total_obtained / total_max) * 100

    # ===== GRADE SYSTEM =====
    if percentage < 35:
        grade = "FAIL"
    elif percentage < 50:
        grade = "C"
    elif percentage < 75:
        grade = "B"
    else:
        grade = "A"

    class_data.append({
        "name": name,
        "obtained": total_obtained,
        "total": total_max,
        "percentage": round(percentage, 2),
        "grade": grade
    })

# ===== FINAL REPORT =====
print("\n\n========== CLASS REPORT ==========")
print("Class Name:", class_name)

print("\nName\t\tTotal\tPercentage\tGrade")

for student in class_data:
    print(f"{student['name']}\t\t{student['obtained']}/{student['total']}\t"
          f"{student['percentage']}%\t\t{student['grade']}")

print("==================================")