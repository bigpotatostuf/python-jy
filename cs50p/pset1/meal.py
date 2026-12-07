def main():
    time = input("What time is it? ").strip()
    print(convert(time))


def convert(time):
    hr, min = time.split(":")
    hr = int(hr)
    if 7 <= hr < 8 or (hr == 8 and min == 0):
        return "Breakfast Time"
    elif 12 <= hr < 13 or (hr == 13 and min == 0):
        return "Lunch Time"
    elif 18 <= hr < 19 or (hr == 19 and min == 0):
        return "Dinner Time"
    else:
        return exit()
        


if __name__ == "__main__":
    main()