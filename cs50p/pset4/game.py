import random
while True:
    try:
        level = int(input("Level: "))
        if level <= 0:
            continue
        else:
            break
    except ValueError:
        continue

target = random.randint(1, level)
while True:
    guess = int(input("Guess: "))
    if guess < target:
        print("Too small!")
    elif guess > target:
        print("Too large!")
    else:
        print("Just right!")
        break