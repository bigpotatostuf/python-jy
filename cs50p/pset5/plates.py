def main():
    plate = input("Plate: ")
    if is_valid(plate):
        print("Valid")
    else:
        print("Invalid")


def is_valid(s):
    letters = ""
    num = ""
    numbers = [str(i) for i in range(10)]
    s = s.strip()
    if 2 > len(s) or len(s) > 6:
        return False
    for c in s:
        if not c.isalnum():
            return False
        if c in numbers and (letters == '' or (c == '0' and num == '')):
            return False
        if c.isalpha() and num != "":
            return False
        elif c in numbers:
            num += c
        else:
            letters += c
    if len(letters) < 2:
        return False
    return True
    
if __name__ == "__main__":
    main()