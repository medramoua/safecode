
filename = "hh.txt"
with open(filename, "r", encoding="utf-8", errors="ignore") as f:
    content = f.read()
words = content.split()
numeric_codes = [word for word in words if word.isdigit() and 4 <= len(word) <= 6]
for code in numeric_codes:
    print(code)
