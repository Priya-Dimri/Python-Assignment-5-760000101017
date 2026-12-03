f = open("sample.txt", "r")
print("Is file closed before close()?", f.closed)
f.close()
print("Is file closed after close()?", f.closed)
