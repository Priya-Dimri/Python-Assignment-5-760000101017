import os

f = open("lifecycle.txt", "w")
f.write("Created, written, read, closed, and deleted.")
f.close()

f = open("lifecycle.txt", "r")
print("Content:", f.read())
f.close()

os.remove("lifecycle.txt")
print("File closed and deleted successfully.")
