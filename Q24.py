with open("sample.txt", "r+") as f:
    content = f.read()
    print("Read in r+ mode:", content[:30])
    f.seek(0)
    f.write("Python")
