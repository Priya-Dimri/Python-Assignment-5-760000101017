import os

with open("temp_delete.txt", "w") as f:
    f.write("File to be deleted.")
os.remove("temp_delete.txt")
print("File deleted successfully.")
