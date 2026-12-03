with open("sample.txt", "r") as src, open("reverse_sample.txt", "w") as dst:
    dst.write(src.read()[::-1])
print("Reversed character content saved in reverse_sample.txt")
