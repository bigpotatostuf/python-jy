groc = {}
while True:
    try:
        item = input().upper()
        groc[item] += 1
    except KeyError:
        groc[item] = 1
    except (EOFError, KeyboardInterrupt):
        break

sort_groc = dict(sorted(groc.items()))
for item in sort_groc:
    print(sort_groc[item], item)