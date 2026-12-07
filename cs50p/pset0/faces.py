happy = '🙂'
sad = '🙁'

def main():
    text = input("Enter text: ")
    print(convert(text))


def convert(str):
    str = str.replace(":)", happy)
    str = str.replace(":(", sad)
    return str
    
main()
        