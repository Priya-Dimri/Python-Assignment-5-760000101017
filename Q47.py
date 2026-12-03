import os

path = "sample.txt"
if os.path.isfile(path):
    print(path, "is a file.")
elif os.path.isdir(path):
    print(path, "is a directory.")
