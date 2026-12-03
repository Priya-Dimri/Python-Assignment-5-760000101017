with open("wplus_demo.txt", "w+") as f:
    f.write("Written using w+ mode.")
    f.seek(0)
    print(f.read())
