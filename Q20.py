with open("numbers.txt", "w") as f:
    for i in range(1, 101):
        f.write(str(i) + "
")
print("First 100 natural numbers saved.")
