import os

if os.path.exists("sample.txt"):
    print("Exists: True")
    print("Size in bytes:", os.path.getsize("sample.txt"))
