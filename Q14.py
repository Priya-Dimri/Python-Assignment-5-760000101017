text = input("Enter text to save in file: ")
with open("user_text.txt", "w") as f:
    f.write(text)
print("Text saved.")
