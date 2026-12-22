def main():
    text = input("Input: ")
    print(shorten(text))

def shorten(text):
    vowels = ['a', 'e', 'i', 'o', 'u']
    output = ""
    for c in text:
        if c.lower() not in vowels:
            output += c
    return output

if __name__ == "__main__":
    main()