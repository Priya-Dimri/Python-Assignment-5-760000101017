with open("sample.txt", "r") as f1, open("file2.txt", "r") as f2, open("merged.txt", "w") as out:
    out.write(f1.read() + "
" + f2.read())
print("Merged into merged.txt")
