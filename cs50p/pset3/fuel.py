while True:
    x,y = input("Fraction: ").strip().split('/')
    try:
        x = int(x)
        y = int(y)
        if x < 0 or y < 0 or x > y:
            continue

        tank = x/y

    except ValueError:
        continue
    except ZeroDivisionError:
        continue
    else:
        break
    
percent = round(tank * 100)
if percent <= 1:
    print("E")
elif percent >= 99:
    print('F')
else:
    print(percent,"%",sep='')