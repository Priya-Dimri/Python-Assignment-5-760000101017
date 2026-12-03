with open("aplus_demo.txt", "a+") as f:
    f.write("Appended using a+ mode.
")
    f.seek(0)
    print(f.read())
