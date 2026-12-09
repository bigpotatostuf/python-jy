text = input("Input: ")
vowels = ['a', 'e', 'i', 'o', 'u']
output = ""
for c in text:
    if c.lower() not in vowels:
        output += c
print(output)