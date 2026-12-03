with open("sample.txt", "r") as f:
    text = f.read().lower()
    vowels = sum(1 for ch in text if ch in "aeiou")
    print("Total vowels:", vowels)
