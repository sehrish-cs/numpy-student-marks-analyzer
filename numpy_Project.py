import numpy as np

"""
Student Marks Analysis System

Features:
- Total marks calculation
- Percentage calculation
- Topper identification
- Failed student detection
- Grade assignment
"""

PASS_MARK = 39

names = np.array(["Adam", "Steve", "Claire", "Ella", "Jason"])

marks = np.array([
    [89, 98, 97, 90, 96],
    [76, 89, 66, 90, 92],
    [67, 90, 89, 87, 76],
    [31, 20, 45, 45, 19],
    [36, 69, 30, 40, 21]
])

total = np.sum(marks, axis=1)
percentage = (total / 500) * 100

highest_index = total.argmax()
highest_score = total[highest_index]
topper = names[highest_index]
highest_percentage = percentage[highest_index]

failed_students = 0
failed = []

print("------ Marks Record ------")

for i in range(len(names)):
    if percentage[i] < PASS_MARK:
        failed.append(names[i])
        failed_students += 1

for i in range(len(names)):
    print(f"{names[i]}'s Marks Status")
    print(f"Total Marks: {total[i]}")
    print(f"Marks Percentage: {percentage[i]:.2f}%")
    print()

print(
    f"Topper: {topper} ---- Highest Score: {highest_score} ---- Percentage: {highest_percentage:.2f}%"
)

print("\nFailed Students:")
for i in range(len(names)):
    if percentage[i] < PASS_MARK:
        print(f"{names[i]} - {percentage[i]:.2f}%")

print(f"\nTotal Failed Students: {failed_students}")

print("\n------------ GRADE SCORE -----------")

for i in range(len(names)):
    if percentage[i] >= 90:
        grade = "A+"
    elif percentage[i] >= 80:
        grade = "A"
    elif percentage[i] >= 70:
        grade = "B+"
    elif percentage[i] >= 60:
        grade = "B"
    elif percentage[i] >= 50:
        grade = "C"
    elif percentage[i] >= PASS_MARK:
        grade = "P"
    else:
        grade = "F"

    print(f"{names[i]} - {grade}")