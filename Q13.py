lines = ["First line
", "Second line
", "Third line
"]
with open("multiline.txt", "w") as f:
    f.writelines(lines)
print("Lines written using writelines().")
