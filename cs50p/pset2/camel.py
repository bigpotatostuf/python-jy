def main():
    text = input("Enter the text: ")
    snake_case(text)
    
def snake_case(text):
    output =""
    for char in text:
        if char.isupper():
            if output:
                output += '_'
            output += char.lower()
        else:
            output += char
    print(output)
    
    
main()