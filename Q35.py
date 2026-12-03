target = input("Enter word to search: ")
with open("sample.txt", "r") as f:
    if target in f.read():
        print("Word found in file.")
    else:
        print("Word not found.")
