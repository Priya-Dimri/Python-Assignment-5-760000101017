with open("sample.txt", "r") as f:
    f.seek(7)
    print("Pointer moved to:", f.tell())
    print(f.read(15))
