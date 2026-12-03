with open("mode_demo.txt", "w") as f:
    f.write("Initial content (overwrites existing).
")

with open("mode_demo.txt", "a") as f:
    f.write("Appended content (adds at the end).
")

with open("mode_demo.txt", "r") as f:
    print(f.read())
