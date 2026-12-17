name = []
while True:
    try:
        name.append(input("Name: "))
    except (EOFError, KeyboardInterrupt):
        break

adieu = "Adieu, adieu, to "

if len(name) == 1:
    print(adieu + name[0])
elif len(name) == 2:
    print(f'{adieu}{name[0]} and {name[1]}')
else:
    adieu += ', '.join(name[:-1]) + ", and " + name[-1]
    print(adieu)
    
        