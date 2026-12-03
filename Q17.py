with open("sample.txt", "r") as src, open("copy_sample.txt", "w") as dst:
    dst.write(src.read())
print("File copied successfully.")
