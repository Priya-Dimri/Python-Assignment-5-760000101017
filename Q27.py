with open("sample.txt", "r") as f:
    print("Initial position:", f.tell())
    f.read(10)
    print("Position after reading 10 chars:", f.tell())
