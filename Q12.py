names = ["Priya\n", "Ananya\n", "Rohan\n", "Kavya\n", "Aarav\n"]
with open("students.txt", "w") as f:
    f.writelines(names)
print("Five student names written.")
