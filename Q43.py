import os

with open("old_name.txt", "w") as f:
    f.write("Temporary file to rename.")
os.rename("old_name.txt", "new_name.txt")
print("File renamed successfully.")
