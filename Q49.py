import os

with open("before_rename.txt", "w") as f:
    f.write("Hello after renaming!")

os.rename("before_rename.txt", "after_rename.txt")

with open("after_rename.txt", "r") as f:
    print(f.read())
