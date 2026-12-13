months = [
    "January",
    "February",
    "March",
    "April",
    "May",
    "June",
    "July",
    "August",
    "September",
    "October",
    "November",
    "December"
]

def mnth_name(dt):
    month = months.index(dt[0]) + 1
    date, year = dt[1].replace(',', ""), dt[2]
    print(f"{year.zfill(4)}-{month:02d}-{date.zfill(2)}")


def mnth_number(dt):
    month, date, year = dt
    print(f"{year.zfill(4)}-{month.zfill(2)}-{date.zfill(2)}")
    

while True:
    dt = input().strip()
    if ' ' in dt:
        dt = dt.split(' ')
        if dt[0].title() not in months:
            continue
        else:
            mnth_name(dt)
            break
    elif '/' in dt:
        dt = dt.split('/')
        if dt[0].isnumeric() and (0 < int(dt[0]) < 13) and (0 < int(dt[1]) < 32):
            mnth_number(dt)
            break
        else:
            continue