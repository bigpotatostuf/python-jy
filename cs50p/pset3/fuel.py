while True:
    x,y = input("Fraction: ").strip().split('/')
    try:
        x = int(x)
        y = int(y)
        if x < 0 or y < 0 or x > y:
            continue

        percent = round(x/y * 100)

    except (ValueError, ZeroDivisionError):
        continue
    else:
        break
    
if percent <= 1:
    print("E")
elif percent >= 99:
    print('F')
else:
    print(percent,"%",sep='')