import random


def main():
    score = 0
    level = get_level()
    for _ in range(0,10):
        x,y = generate_integer(level), generate_integer(level)
        answer = x+y
        incorrect = 0
             
        while incorrect < 3:
            try:
                user = int(input(f'{x} + {y} = '))
            except ValueError:
                print("EEE")
                incorrect += 1
                continue
            else:
                if user == answer:
                    score += 1
                    break
                else:
                    incorrect += 1
                    print("EEE")
        
        if incorrect == 3:
            print(f'{x} + {y} = {answer}')
    
    print("Score:", score)


def get_level():
    while True:
        level = int(input("Level:"))
        if level in [1,2,3]:
            return level


def generate_integer(level):
    if level not in [1,2,3]:
        raise ValueError
    start = 10**(level - 1) if level != 1 else 0
    end = 10**level - 1
    return random.randint(start, end)


if __name__ == "__main__":
    main()