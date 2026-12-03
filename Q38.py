with open("sample.txt", "r") as src, open("upper_sample.txt", "w") as dst:
    dst.write(src.read().upper())
print("Converted to uppercase in upper_sample.txt")
